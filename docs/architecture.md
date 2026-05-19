# Architecture Overview

This repository now configures the starter into a chat-first Zurich tax guidance
app while preserving the starter’s package boundaries.

The current product focus is:

- Zurich personal tax guidance for educational use
- a ChatKit-based finance chat frontend
- OpenAI Agents SDK orchestration for the assistant persona
- local and Docker execution

## Source layout

- `src/agentic_project_starter/runtime`
  - runtime bootstrap, application context, and service wiring
- `src/agentic_project_starter/shared`
  - typed settings and shared helpers
- `src/agentic_project_starter/api`
  - FastAPI routes and ASGI entrypoint
- `src/agentic_project_starter/cli`
  - argparse commands for local runtime, doctor checks, agent runs, and ETL runs
- `src/agentic_project_starter/agentic`
  - starter agent registry, request/response models, and OpenAI Agents SDK stubs
- `src/agentic_project_starter/chat`
  - Zurich tax assistant profile, chat service seam, file-backed chat storage, and the ChatKit adapter
- `src/agentic_project_starter/etl`
  - ETL job registry and starter execution contracts
- `frontend`
  - Vite + React ChatKit UI shell for the finance chat experience

## Runtime model

- Local execution uses `uv run agentic-starter ...`
- Container execution uses the same CLI inside Docker
- FastAPI exposes a minimal service surface:
  - `/healthz`
  - `/v1/runtime/summary`
  - `/chatkit` for the self-hosted chat accelerator

The runtime summary includes assistant metadata and guardrails so tests and
operators can inspect the active product profile.

## Assistant behavior

- The chat coordinator loads product context through a tool before each turn.
- The responder focuses on Zurich tax preparation topics and asks clarifying questions when facts are missing.
- The assistant is instructed to avoid pretending certainty on rates, deadlines, or filing positions.
- High-stakes or ambiguous situations are escalated to official Zurich sources or a qualified Swiss tax professional.

## Extension path

1. Add Zurich-specific retrieval or official-source lookup before expanding legal specificity.
2. Replace file-backed chat storage if the app needs multi-user persistence.
3. Add domain routers and services if the product grows beyond chat.
4. Replace ETL stubs only when the app needs ingestion or analytics pipelines.
