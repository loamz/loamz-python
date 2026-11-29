#!/usr/bin/env bash
# Makes a product's models and calls from its vendored API description: contracts/generate.sh agents
# The generator is openapi-python-client (the openapi-generators project), pinned here; its output is checked in under the product's
# `_generated` package and never edited by hand. CI runs this and fails on any difference.
set -euo pipefail
product=${1:?product name, for example agents}
here=$(cd "$(dirname "$0")/.." && pwd)
spec="$here/contracts/$product/v1/openapi.yaml"
target="$here/sdk/python/$product/src/loamz/$product/_generated"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
# Operations the engine marks `x-internal` (its own protocols: the runner, WebDAV, the proxies) are not part of what a client offers.
python3 - "$spec" "$work/spec.yaml" <<'PY'
import sys
import yaml

document = yaml.safe_load(open(sys.argv[1]))
for path, item in list(document["paths"].items()):
    for method in [m for m, op in item.items() if isinstance(op, dict) and op.get("x-internal")]:
        del item[method]
    if not any(isinstance(op, dict) for op in item.values()):
        del document["paths"][path]
yaml.safe_dump(document, open(sys.argv[2], "w"), sort_keys=False)
PY
printf 'project_name_override: loamz-%s\npackage_name_override: _generated\n' "$product" > "$work/config.yml"
uvx --from "openapi-python-client==${GENERATOR_VERSION:-0.30.0}" openapi-python-client generate \
  --path "$work/spec.yaml" --meta none --output-path "$work/out" --config "$work/config.yml"
rm -rf "$target"
mkdir -p "$(dirname "$target")"
cp -r "$work/out" "$target"
echo "generated $product from $(cat "$here/contracts/$product/v1/COMMIT")"
