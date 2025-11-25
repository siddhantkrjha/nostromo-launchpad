# Nostromo Launchpad (Qubic)

Production-grade launchpad platform for the Qubic Network. Built to run end-to-end inside GitHub Codespaces.

## Monorepo Layout

- contracts/                → Smart contract specs, DSL-agnostic templates (no Qubic syntax yet)
- core/                     → Core protocol logic (language-agnostic specs + reference models)
- factory/                  → Factory module specs (instance orchestration)
- backend/                  → FastAPI backend service
- src/                      → Qubic Integration Layer (client, tx builder, wallet flow)
- frontend/                 → Next.js 15 app with Tailwind
- app/                      → Orchestration CLI and scripts
- scripts/                  → Dev/ops scripts
- docs/                     → Architecture documentation
- tests/                    → End-to-end and unit tests

## Status

Bootstrap scaffolding only. No Qubic-specific syntax implemented yet to avoid hallucination. We will iterate with confirmations.

## Getting Started (Codespaces)

1. Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

2. Frontend

```bash
cd frontend
npm install
npm run dev -- --port 3000
```

3. Integration Layer Tests

```bash
cd src
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest -q
```

## Decisions

- Backend: Python FastAPI for reliability and typing.
- Frontend: Next.js 15 App Router with Tailwind CSS.
- Qubic: We will add real Qubic SDK calls once specs are confirmed. Initially using typed interfaces and mock adapters.

## Commands

- Format backend: `ruff check --fix backend && ruff format backend`
- Format src: `ruff check --fix src && ruff format src`
- Frontend lint: `npm run lint` (frontend)

## Useful Links

- [Nostromo Overview](https://example.com/nostromo-overview)
- [Nostromo Launchpad Blog](https://blog.qubic.org/nostromo-launchpad)
- [Qubic Documentation](https://docs.qubic.org)

