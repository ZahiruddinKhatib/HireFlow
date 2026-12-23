from mcp.server.fastmcp import FastMCP
from mcp.server.transport_security import TransportSecuritySettings
from database import init_db, list_jobs, create_job, get_job, update_job, delete_job

mcp = FastMCP(
    "HireFlow",
    stateless_http=True,
    transport_security=TransportSecuritySettings(
        allowed_hosts=[
            "hireflow-iqru.onrender.com",
            "hireflow-iqru.onrender.com:*",
            "localhost",
            "localhost:*",
            "127.0.0.1",
            "127.0.0.1:*",
        ]
    ),
)

@mcp.tool()
def create_job_listing(
    title: str,
    company: str,
    location: str,
    experience: str = "",
    salary: str = "",
    description: str = "",
    responsibilities: str = "",
    skills: str = "",
    status: str = "Draft"
) -> dict:
    """Create and save a recruitment job listing in HireFlow."""
    init_db()
    return create_job(locals())

@mcp.tool()
def list_job_listings() -> list:
    """List all job listings currently saved in HireFlow."""
    init_db()
    return list_jobs()

@mcp.tool()
def update_job_listing(
    job_id: int,
    title: str,
    company: str,
    location: str,
    experience: str = "",
    salary: str = "",
    description: str = "",
    responsibilities: str = "",
    skills: str = "",
    status: str = "Draft"
) -> dict:
    """Update an existing job listing in HireFlow."""
    init_db()
    if not get_job(job_id):
        return {"error": f"Job {job_id} was not found"}
    return update_job(job_id, {
        "title": title, "company": company, "location": location,
        "experience": experience, "salary": salary, "description": description,
        "responsibilities": responsibilities, "skills": skills, "status": status
    })

@mcp.tool()
def delete_job_listing(job_id: int) -> dict:
    """Delete a job listing from HireFlow by its ID."""
    init_db()
    return {"deleted": delete_job(job_id), "job_id": job_id}
