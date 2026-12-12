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
# The only other change to the description: raw bytes (`application/octet-stream`) are typed as binary.
uv run --quiet --no-project --with "pyyaml==6.0.3" python3 - "$spec" "$work/spec.yaml" <<'PY'
import sys
import yaml

document = yaml.safe_load(open(sys.argv[1]))


def binary(media: dict) -> None:
    # The engine describes raw bytes as an array of small integers; the generator wants them as `string` / `binary`.
    schema = media.get("schema", {})
    if schema.get("type") == "array" and schema.get("items", {}).get("type") == "integer":
        media["schema"] = {"type": "string", "format": "binary"}


for path, item in list(document["paths"].items()):
    for method in [m for m, op in item.items() if isinstance(op, dict) and op.get("x-internal")]:
        del item[method]
    if not any(isinstance(op, dict) for op in item.values()):
        del document["paths"][path]
        continue
    for op in item.values():
        if not isinstance(op, dict):
            continue
        for name, media in op.get("requestBody", {}).get("content", {}).items():
            if name == "application/octet-stream":
                binary(media)
        for response in op.get("responses", {}).values():
            for name, media in response.get("content", {}).items():
                if name == "application/octet-stream":
                    binary(media)
yaml.safe_dump(document, open(sys.argv[2], "w"), sort_keys=False)
PY
printf 'project_name_override: loamz-%s\npackage_name_override: _generated\n' "$product" > "$work/config.yml"
uvx --from "openapi-python-client==${GENERATOR_VERSION:-0.30.0}" openapi-python-client generate \
  --path "$work/spec.yaml" --meta none --output-path "$work/out" --config "$work/config.yml"
rm -rf "$target"
mkdir -p "$(dirname "$target")"
cp -r "$work/out" "$target"
echo "generated $product from $(cat "$here/contracts/$product/v1/COMMIT")"
