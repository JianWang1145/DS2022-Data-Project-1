#!/usr/bin/env bash

set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")"

case "${1:-}" in
    --sample)
        uv run python scripts/use_local.py sample_local.json
        shift
        ;;
    --local)
        uv run python scripts/use_local.py local_data.json
        shift
        ;;
    *)
        uv run python scripts/data_extraction.py
        ;;
esac

uv run python scripts/data_transformation.py

if [[ "$#" -gt 0 ]]; then
    uv run python scripts/upload_data.py "$@"
fi