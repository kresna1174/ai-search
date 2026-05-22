# ProductSearch

FastAPI + Celery project for AI-powered ecommerce product search.

## What this project does

ProductSearch accepts a product query, generates ecommerce-focused search queries with an OpenAI-compatible LLM, searches product-related results using DuckDuckGo via `ddgs`, summarizes each result, then creates a product comparison report.

Example use cases:

- Find best products for a specific budget
- Compare ecommerce product options
- Collect product features, prices, pros, cons, and buying sources
- Generate AI-assisted product recommendation reports

## Tech stack

- FastAPI for HTTP API
- Celery for background jobs
- Redis as Celery broker
- OpenAI SDK with OpenRouter-compatible config
- DDGS/DuckDuckGo for web search
- SQLModel + Alembic for database setup
- Scalar API docs at `/scalar`

## Main endpoint

```http
POST /product-search/
Content-Type: application/json

{
  "query": "best wireless headphones under 500k"
}
```

Response:

```json
{
  "message": "product search job in-process!"
}
```

The worker writes the generated report to `report.md`.

## Environment variables

Copy `.env.example` to `.env` and fill the API key.

```env
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1
OPENROUTER_API_KEY=
OPENROUTER_MODEL=gpt-4o
```

Optional defaults:

```env
DB_URL=sqlite:///./dev.db
REDIS_URL=redis://localhost:6379/0
```

## Run locally

Install dependencies:

```bash
uv sync
```

Run migrations:

```bash
make migrate
```

Run API server:

```bash
make dev
```

Run worker:

```bash
make worker
```

Worker uses Celery `-P solo` because Celery prefork can crash on macOS/Python 3.13.

## Project flow

1. Client sends product query to `/product-search/`
2. FastAPI queues Celery task
3. LLM generates 5 ecommerce search queries
4. DDGS searches web results for each query
5. LLM summarizes product info from results
6. LLM creates final comparison report
7. Report saved as `report.md`

## Important files

- `app/main.py` — FastAPI app setup
- `app/modules/product/router.py` — product search endpoint
- `app/modules/product/tasks.py` — Celery background task
- `app/modules/product/services.py` — LLM + search workflow
- `app/modules/product/prompts.py` — AI prompts
- `app/core/settings.py` — environment config
- `app/worker.py` — Celery app setup
