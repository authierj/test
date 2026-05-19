# Getting Started

## 1. Initialize the project

```bash
cp .env.example .env
make setup
```

Add your `OPENAI_API_KEY` to `.env` if you plan to enable live Zurich tax chat responses.

## 2. Run locally

```bash
make doctor
make serve
make frontend
```

The backend stays available on `http://127.0.0.1:8000`. The chat-first frontend
runs on `http://127.0.0.1:5173` and talks to the self-hosted `/chatkit`
endpoint through the Vite dev proxy. Add `OPENAI_API_KEY` to `.env` before
sending live chat messages. The frontend template already includes the required
ChatKit web component loader in `frontend/index.html`.

Suggested first prompts:

- "I moved to Zurich this year. What documents should I gather for my first tax return?"
- "I am a salaried employee in Zurich. Which deductions should I review before filing?"
- "I pay withholding tax in Zurich. What facts matter before I decide whether to seek professional advice?"

## 3. Run placeholder workflows

```bash
make agent
make etl
```

## 4. Run tests and checks

```bash
make check
```

## 5. Run the change quiz

Use this before opening a PR. In downstream repos created from this template,
the quiz verification job runs on pull requests by default unless
`CHANGE_QUIZ_REQUIRED=false` is set in GitHub:

```bash
make quiz
```

See [Change Understanding Quiz](change-quiz.md) for GitHub enforcement details.

## 6. Build and run with Docker

```bash
make docker-up
```

In Docker mode, FastAPI serves the built frontend bundle directly from
`frontend/dist`, so the chat UI and backend share the same origin.
