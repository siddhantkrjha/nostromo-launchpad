#!/usr/bin/env bash
set -euo pipefail

# Run backend and frontend concurrently for local dev

python -m venv backend/.venv
source backend/.venv/bin/activate
pip install -r backend/requirements.txt
uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000 &
BACKEND_PID=$!

deactivate

pushd frontend >/dev/null
npm install --legacy-peer-deps
npm run dev -- --port 3000 &
FRONTEND_PID=$!
popd >/dev/null

trap 'kill $BACKEND_PID $FRONTEND_PID' EXIT
wait
