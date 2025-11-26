# Nostromo Launchpad

Monorepo containing FastAPI backend and Next.js frontend for the Qubic launchpad.

## Structure
- backend: FastAPI service
- frontend: Next.js 14 app router + Tailwind
- scripts: helper and e2e scripts
- tests: backend tests

## Prereqs
- Python 3.12+
- Node.js 20+
- jq (for e2e)

## Backend
Install and run:

```
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Endpoints:
- GET /healthz
- POST /api/wallet/connect
- POST /api/token/create
- POST /api/token/deploy
- POST /api/presale/create
- POST /api/liquidity/lock
- WS  /ws/analytics/{tokenId}

## Frontend
```
cd frontend
npm ci
npm run dev -- --port 3000
```

## Tests
Backend unit/integration tests:
```
cd backend && python -m venv .venv && source .venv/bin/activate && pip install -r requirements.txt
cd ..
pytest -q
```

Frontend tests:
```
cd frontend
npm test
```

## E2E
```
chmod +x scripts/e2e_test.sh
./scripts/e2e_test.sh
```

This starts backend and frontend, exercises endpoints, and reports PASS/FAIL.
