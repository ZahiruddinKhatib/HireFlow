# HireFlow

A small recruitment operations application for the Volopay Product & Tech assignment.

## What it does
- FastAPI web backend and dashboard
- SQLite persistence
- Create, list, update and delete job listings
- Publish/unpublish jobs
- MCP tools for Claude: `create_job_listing`, `list_job_listings`, `update_job_listing`, `delete_job_listing`
- No AI API calls or AI model inside the application

## Run on Windows
1. Install Python 3.11 or newer from https://www.python.org/downloads/
2. Open this folder in VS Code.
3. Open Terminal > New Terminal.
4. Run:

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

5. Open http://127.0.0.1:8000
6. Health check: http://127.0.0.1:8000/health
7. MCP endpoint: http://127.0.0.1:8000/mcp

The local MCP endpoint is only reachable from your computer. To connect Claude remotely, deploy the service with a public HTTPS URL and configure Claude's custom connector to use `https://YOUR-DOMAIN/mcp`.

## Deployment note
For production, configure `DATABASE_PATH` to a persistent disk path, such as `/var/data/hireflow.db`, and attach a persistent disk at `/var/data`. Do not use an ephemeral filesystem for SQLite data.

## Important
This is an MVP starter. Before submitting, test all CRUD operations and the MCP connection using Claude's actual connector. A running local dashboard alone does not satisfy the remote MCP requirement.
