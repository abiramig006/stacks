# StockWise AI — Backend

FastAPI + SQLAlchemy + PostgreSQL backend foundation for **StockWise AI**.

## Folder Structure

```text
backend/
├── app/
│   ├── __init__.py
│   ├── main.py          # FastAPI app, CORS, global error handling, router registration
│   ├── config.py        # Environment variables loaded via Pydantic Settings
│   ├── database.py      # SQLAlchemy engine, session factory, Base, get_db(), health check
│   ├── models/          # SQLAlchemy ORM table models (future)
│   ├── schemas/         # Pydantic request/response schemas
│   │   └── health.py
│   ├── routes/          # API endpoint routers
│   │   └── health.py
│   ├── services/        # Business logic layer (future)
│   └── ai/              # AI/ML forecasting & LLM modules (future)
├── .env.example         # Environment variable template (safe to commit)
├── .gitignore
├── requirements.txt     # Python dependencies
└── README.md
```

## Prerequisites

- **Python 3.10+** (tested with Python 3.13)
- **PostgreSQL 14+** (optional for verifying the initial `/api/health` startup, required for database features)

## Setup Instructions

### 1. Open the `backend` folder

```powershell
cd backend
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env`:

**Windows (PowerShell):**

```powershell
Copy-Item .env.example .env
```

**macOS / Linux:**

```bash
cp .env.example .env
```

Open `.env` and set your PostgreSQL password or full `DATABASE_URL`.  
Never commit `.env` or hardcode passwords in Python files.

> **Tip:** Make sure you have created the PostgreSQL database (for example, `stockwise_ai`) before connecting:
> ```sql
> CREATE DATABASE stockwise_ai;
> ```

### 5. Run the development server

```bash
uvicorn app.main:app --reload
```

The API will be available at:
- **Root:** http://127.0.0.1:8000/
- **Health Check:** http://127.0.0.1:8000/api/health
- **Swagger UI (Interactive Docs):** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

## Health Endpoint Response

`GET /api/health`

```json
{
  "status": "ok",
  "app": "StockWise AI",
  "version": "0.1.0",
  "environment": "development",
  "database": "not_configured",
  "database_message": "DATABASE_URL is not set. Configure your .env file to connect PostgreSQL."
}
```

Once PostgreSQL is running and `.env` is configured, `"database"` will report `"connected"`.
If PostgreSQL cannot be reached, the API still returns HTTP `200` with `"database": "unavailable"` so you can quickly diagnose startup vs. database connectivity issues.

## CORS Configuration

React development servers on ports `3000` (Create React App / Next.js) and `5173` (Vite) are allowed by default. You can customize allowed origins via `CORS_ORIGINS` in `.env` (comma-separated).
