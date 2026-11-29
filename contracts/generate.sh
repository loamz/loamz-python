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
printf 'project_name_override: loamz-%s\npackage_name_override: _generated\n' "$product" > "$work/config.yml"
uvx --from "openapi-python-client==${GENERATOR_VERSION:-0.30.0}" openapi-python-client generate \
  --path "$spec" --meta none --output-path "$work/out" --config "$work/config.yml"
rm -rf "$target"
mkdir -p "$(dirname "$target")"
cp -r "$work/out" "$target"
echo "generated $product from $(cat "$here/contracts/$product/v1/COMMIT")"
