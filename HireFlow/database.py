import os
import sqlite3
from pathlib import Path

DB_PATH = os.getenv("DATABASE_PATH", "hireflow.db")

def connect():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with connect() as conn:
        conn.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            company TEXT NOT NULL,
            location TEXT NOT NULL,
            experience TEXT,
            salary TEXT,
            description TEXT,
            responsibilities TEXT,
            skills TEXT,
            status TEXT DEFAULT 'Draft',
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """)

def row_to_dict(row):
    return dict(row) if row else None

def list_jobs():
    with connect() as conn:
        rows = conn.execute("SELECT * FROM jobs ORDER BY id DESC").fetchall()
        return [dict(r) for r in rows]

def get_job(job_id):
    with connect() as conn:
        return row_to_dict(conn.execute("SELECT * FROM jobs WHERE id=?", (job_id,)).fetchone())

def create_job(data):
    fields = ["title","company","location","experience","salary","description","responsibilities","skills","status"]
    values = [data.get(k, "") for k in fields]
    with connect() as conn:
        cur = conn.execute(
            f"INSERT INTO jobs ({','.join(fields)}) VALUES ({','.join(['?']*len(fields))})",
            values
        )
        job_id = cur.lastrowid
    return get_job(job_id)

def update_job(job_id, data):
    fields = ["title","company","location","experience","salary","description","responsibilities","skills","status"]
    with connect() as conn:
        conn.execute(
            "UPDATE jobs SET " + ", ".join(f"{k}=?" for k in fields) + " WHERE id=?",
            [data.get(k, "") for k in fields] + [job_id]
        )
    return get_job(job_id)

def delete_job(job_id):
    with connect() as conn:
        cur = conn.execute("DELETE FROM jobs WHERE id=?", (job_id,))
        return cur.rowcount > 0
