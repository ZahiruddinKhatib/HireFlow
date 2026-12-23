import os
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

from database import init_db, list_jobs, create_job, get_job, update_job, delete_job
from mcp_server import mcp

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    async with mcp.session_manager.run():
        yield

app = FastAPI(title="HireFlow", description="Recruitment operations platform", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:6274",
        "http://localhost:6274"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["Mcp-Session-Id", "Mcp-Protocol-Version"]
)
app.mount("/static", StaticFiles(directory="static"), name="static")

class JobInput(BaseModel):
    title: str = Field(min_length=2, max_length=120)
    company: str = Field(min_length=2, max_length=120)
    location: str = Field(min_length=2, max_length=120)
    experience: str = ""
    salary: str = ""
    description: str = ""
    responsibilities: str = ""
    skills: str = ""
    status: str = "Draft"

@app.get("/")
def home():
    return FileResponse("static/index.html")

@app.get("/health")
def health():
    return {"status": "ok", "app": "HireFlow"}

@app.get("/jobs")
def jobs():
    return list_jobs()

@app.post("/jobs")
def add_job(job: JobInput):
    return create_job(job.model_dump())

@app.put("/jobs/{job_id}")
def edit_job(job_id: int, job: JobInput):
    if not get_job(job_id):
        raise HTTPException(status_code=404, detail="Job not found")
    return update_job(job_id, job.model_dump())

@app.delete("/jobs/{job_id}")
def remove_job(job_id: int):
    if not delete_job(job_id):
        raise HTTPException(status_code=404, detail="Job not found")
    return {"message": "Job deleted"}

app.mount("/", mcp.streamable_http_app())
