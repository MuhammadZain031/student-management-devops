#!/usr/bin/env bash
set -euo pipefail

python --version
python -m pip install -r requirements.txt
python -m pytest -v
python -m compileall -q app.py config.py tests

if command -v docker >/dev/null 2>&1; then
  docker compose config >/dev/null
  echo "Docker Compose configuration: OK"
fi

if command -v terraform >/dev/null 2>&1; then
  cd terraform
  terraform validate
fi

echo "Verification completed"
