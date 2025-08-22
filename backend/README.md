# Style AI Backend

FastAPI backend service for the Style AI fashion search application.

## Setup

1. Create virtual environment: `uv venv`
2. Activate environment: `.venv\Scripts\activate` (Windows) or `source .venv/bin/activate` (Unix)
3. Install dependencies: `uv sync`
4. Run development server: `uvicorn app.main:app --reload`

## API Documentation

Once running, visit:
- Swagger UI: http://localhost:8000/api/v1/docs
- ReDoc: http://localhost:8000/api/v1/redoc

## Environment Variables

Copy `.env.example` to `.env` and configure:
- `FIRECRAWL_API_KEY`: Your FireCrawl API key
- `DATABASE_URL`: PostgreSQL connection string
