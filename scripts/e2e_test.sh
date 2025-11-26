#!/usr/bin/env bash
set -euo pipefail

# Colors
G="\033[0;32m"; R="\033[0;31m"; Y="\033[0;33m"; N="\033[0m"
PASS_COUNT=0; FAIL_COUNT=0

log() { echo -e "${Y}[$(date +%H:%M:%S)]${N} $*"; }
pass() { echo -e "${G}PASS${N} $*"; PASS_COUNT=$((PASS_COUNT+1)); }
fail() { echo -e "${R}FAIL${N} $*"; FAIL_COUNT=$((FAIL_COUNT+1)); }

cleanup() {
  if [[ -n "${BACK_PID:-}" ]]; then kill $BACK_PID || true; fi
  if [[ -n "${FRONT_PID:-}" ]]; then kill $FRONT_PID || true; fi
}
trap cleanup EXIT

# Start backend
log "Starting backend..."
( cd backend && python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt >/dev/null && uvicorn app.main:app --port 8000 >/tmp/backend.log 2>&1 ) &
BACK_PID=$!

# Start frontend
log "Starting frontend..."
( cd frontend && npm ci --silent && npm run dev -- --port 3000 >/tmp/frontend.log 2>&1 ) &
FRONT_PID=$!

# Wait for readiness
attempts=60
until curl -sf http://localhost:8000/healthz >/dev/null 2>&1; do
  attempts=$((attempts-1)); [[ $attempts -le 0 ]] && { cat /tmp/backend.log || true; fail "Backend didn't start"; exit 1; }
  sleep 1
done
pass "Backend healthy"

attempts=60
until curl -sf http://localhost:3000 >/dev/null 2>&1; do
  attempts=$((attempts-1)); [[ $attempts -le 0 ]] && { cat /tmp/frontend.log || true; fail "Frontend didn't start"; exit 1; }
  sleep 1
done
pass "Frontend running"

# Flow
API=http://localhost:8000

log "Connecting wallet"
RESP=$(curl -s -X POST -H 'Content-Type: application/json' $API/api/wallet/connect -d '{"address":"0xabc"}')
[[ $(echo "$RESP" | jq -r .connected) == "true" ]] && pass "Wallet connected" || { echo "$RESP"; fail "Wallet connect"; }

log "Creating token"
RESP=$(curl -s -X POST -H 'Content-Type: application/json' $API/api/token/create -d '{"name":"Test","symbol":"TST","supply":1000000}')
TOKEN=$(echo "$RESP" | jq -r .token_id)
[[ "$TOKEN" != "null" ]] && pass "Token created: $TOKEN" || { echo "$RESP"; fail "Token create"; }

log "Deploying token"
RESP=$(curl -s -X POST -H 'Content-Type: application/json' $API/api/token/deploy -d "{\"token_id\":\"$TOKEN\"}")
[[ $(echo "$RESP" | jq -r .deployed) == "true" ]] && pass "Token deployed" || { echo "$RESP"; fail "Token deploy"; }

log "Creating presale"
RESP=$(curl -s -X POST -H 'Content-Type: application/json' $API/api/presale/create -d "{\"token_id\":\"$TOKEN\",\"softcap\":10,\"hardcap\":20}")
[[ $(echo "$RESP" | jq -r .ok) == "true" ]] && pass "Presale created" || { echo "$RESP"; fail "Presale create"; }

log "Locking liquidity"
RESP=$(curl -s -X POST -H 'Content-Type: application/json' $API/api/liquidity/lock -d "{\"token_id\":\"$TOKEN\",\"amount\":1000,\"days\":30}")
[[ $(echo "$RESP" | jq -r .locked) == "true" ]] && pass "Liquidity locked" || { echo "$RESP"; fail "Liquidity lock"; }

# Websocket test using websocat if available, else skip
if command -v websocat >/dev/null 2>&1; then
  log "Testing analytics websocket"
  OUT=$(timeout 5 websocat -E -n ws://localhost:8000/ws/analytics/$TOKEN | head -n1)
  [[ -n "$OUT" ]] && pass "Websocket message received" || fail "Websocket no message"
else
  log "websocat not installed, skipping websocket test"
fi

log "Summary: PASS=$PASS_COUNT FAIL=$FAIL_COUNT"
if [[ $FAIL_COUNT -eq 0 ]]; then
  echo "E2E PASSED"
  exit 0
else
  echo "E2E FAILED"
  exit 1
fi
