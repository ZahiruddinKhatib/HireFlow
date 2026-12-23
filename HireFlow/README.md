# HireFlow

**AI-powered Recruitment Operations Platform**  
Built for the Volopay Product & Tech Assignment.

HireFlow is a lightweight recruitment management application that allows users to manage job listings through a web dashboard or Claude using the Model Context Protocol (MCP).

## Live Links

- **Live Application:** https://hireflow-iqru.onrender.com/
- **MCP Endpoint:** https://hireflow-iqru.onrender.com/mcp
- **GitHub Repository:** https://github.com/ZahiruddinKhatib/HireFlow

## Features

- FastAPI web backend and dashboard.
- SQLite database for job listing storage.
- Create, view, update and delete job listings.
- Publish and manage job listing statuses.
- Claude integration through MCP.
- Four MCP tools:
  - `create_job_listing`
  - `list_job_listings`
  - `update_job_listing`
  - `delete_job_listing`
- No AI API calls or AI models inside the application.

## Technology Stack

- Python
- FastAPI
- SQLite
- FastMCP / MCP
- HTML, CSS and JavaScript
- Render (deployment)

## Connecting Claude to HireFlow

1. Open Claude.
2. Navigate to **Plugins** and select **Add custom connector**.
3. Enter the following details:

   - Name: `HireFlow`
   - Server URL: `https://hireflow-iqru.onrender.com/mcp`

4. Connect the integration.
5. Start using HireFlow through Claude.

### Example prompts

Create a job listing:

"Using HireFlow, create a Junior Software Tester position at ABC Technologies in Bengaluru."

List job listings:

"Using HireFlow, show me all saved job listings."

Update a listing:

"Using HireFlow, update job ID 1 and change its status to Published."

Delete a listing:

"Using HireFlow, delete job ID 1."

## Run Locally on Windows

**Requirements:** Python 3.11 or newer.

1. Clone the repository.
2. Open the project folder in VS Code.
3. Open Terminal and run:

```powershell
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python -m uvicorn main:app --reload
```

4. Open the dashboard:

http://127.0.0.1:8000

5. Health check:

http://127.0.0.1:8000/health

6. Local MCP endpoint:

http://127.0.0.1:8000/mcp

## Deployment

The application is deployed on Render using a Python web service.

The deployed service uses the following start command:

```bash
uvicorn main:app --host 0.0.0.0 --port $PORT
```

**Storage limitation:** The current Render Free deployment uses an ephemeral filesystem. SQLite records may be lost after restarts or redeployments. For persistent production storage, configure a persistent disk or migrate to a managed database.

## Testing

The following MCP operations were tested successfully using Claude's connected HireFlow integration:

- CREATE — Passed
- LIST — Passed
- UPDATE — Passed
- DELETE — Passed

The application dashboard and live CRUD operations were also verified.

## Project Objective

The objective of HireFlow is to demonstrate how an external AI assistant can interact with a real recruitment management application through MCP, while keeping the application itself independent of AI APIs and models.
