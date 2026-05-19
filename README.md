# Zurich Tax Desk

`Zurich Tax Desk` is a chat-first finance app for people living or working in
Zurich who need help preparing tax questions, organizing filing details, and
understanding common personal-tax scenarios before they act.

The codebase still uses the starter’s FastAPI runtime, ChatKit frontend, and
package boundaries, but the default product behavior is now a Zurich-focused
tax guidance assistant with explicit guardrails for high-stakes decisions.

## Product focus

- Zurich personal tax preparation and orientation
- salary withholding and permit-related questions
- deduction checklists for employees, families, and side-income earners
- document preparation for moves, residency changes, and annual filing
- escalation guidance when users should verify with official sources or a Swiss tax professional

## Guardrails

- The assistant is educational only and does not replace a fiduciary or legal adviser.
- Rates, thresholds, deadlines, and filing positions can vary by year, commune, and user status.
- Users should verify material decisions with the Zurich tax office, their commune, or a qualified Swiss tax professional.

## Quick start

```bash
cp .env.example .env
make setup
make serve
make frontend
```

Add `OPENAI_API_KEY` to `.env` before sending live chat messages.

Local endpoints:

- `GET /healthz`
- `GET /v1/runtime/summary`
- `POST /chatkit`

Frontend:

- `http://127.0.0.1:5173` during Vite development
- same-origin frontend bundle in Docker after `docker compose up --build`

## Common commands

```bash
make setup
make doctor
make check
make serve
make frontend
make frontend-build
make agent
make etl
make quiz
make quiz-verify
make docker-up
```

## Repo layout

```text
.
├── src/agentic_project_starter
│   ├── agentic
│   ├── api
│   ├── chat
│   ├── cli
│   ├── etl
│   ├── runtime
│   └── shared
├── frontend
├── docs
└── .agents/skills
```

The product-specific chat behavior lives under `src/agentic_project_starter/chat`.
The UI shell lives in `frontend/`. The broader runtime layout remains close to
the starter so future domain work can stay incremental.

## Documentation

- [Architecture](docs/architecture.md)
- [Change Understanding Quiz](docs/change-quiz.md)
- [Environment Variables](docs/environment-variables.md)
- [Getting Started](docs/getting-started.md)
- [Local vs Docker](docs/local-vs-docker.md)
