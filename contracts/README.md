# Vendored API descriptions

`contracts/<engine>/v1/openapi.yaml` is the engine's public API as it was when this SDK was written against it; `SHA256` is its hash and `COMMIT`
the engine commit it came from. The engine's own repository makes it (Agents: from the Rust server, `make spec`).

- `contracts/vendor.sh agents` copies the engine's current description (`ENGINE_REPO=<checkout>` when it is not the folder next to this one).
- `contracts/generate.sh agents` makes the product's models and calls from it (`_generated`); CI runs both generators and fails on any difference.
- Then the hand-written client, tests and the SDK's version follow (its major follows the engine's `/api/vN`).
