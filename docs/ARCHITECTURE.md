# Architecture

High-level architecture:

Frontend (Next.js) → Backend API (FastAPI) → Qubic Integration Layer → Qubic Compute Model → Smart Contracts (Core + Factory)

```mermaid
flowchart LR
  FE[Frontend (Next.js)] --> API[Backend API (FastAPI)]
  API --> IL[Qubic Integration Layer]
  IL --> CM[Qubic Compute Model]
  CM --> SC[Smart Contracts: Core + Factory]
```

Initial data model (simplified):

- Project: id, name, description, kyc_required, token_symbol, state
- State transitions: draft → deployed → sale → complete

```mermaid
stateDiagram-v2
    [*] --> draft
    draft --> deployed: deploy_factory_instance
    deployed --> sale: open_sale
    sale --> complete: finalize
```
