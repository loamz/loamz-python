#!/usr/bin/env bash
# Copies an engine's OpenAPI from the checkout next to this repository: contracts/vendor.sh data
# An engine whose next API is not released yet keeps it in another folder of its specs: contracts/vendor.sh agents next
set -euo pipefail
engine=${1:?engine name, for example data}
from=${2:-v1}
here=$(cd "$(dirname "$0")/.." && pwd)
src=${ENGINE_REPO:-$here/../loamz-$engine}
mkdir -p "$here/contracts/$engine/v1"
cp "$src/specs/$engine/$from/openapi.yaml" "$here/contracts/$engine/v1/openapi.yaml"
sha256sum "$here/contracts/$engine/v1/openapi.yaml" | cut -d' ' -f1 > "$here/contracts/$engine/v1/SHA256"
git -C "$src" rev-parse HEAD > "$here/contracts/$engine/v1/COMMIT"
echo "vendored $engine ($from) at $(cat "$here/contracts/$engine/v1/COMMIT")"
