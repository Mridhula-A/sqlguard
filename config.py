import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

class Config:
    PROJECT_NAME = "SQL Injection Detection Tool"
    SECRET_KEY = os.environ.get("SECRET_KEY", "change-this-development-key")
    DATABASE_PATH = str(BASE_DIR / "database" / "scans.db")
    REQUEST_TIMEOUT = 8
    MAX_RESPONSE_BYTES = 1_000_000
