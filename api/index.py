"""Vercel serverless entrypoint pointing to YCLUSIVE/YCLUSIVE/app.py."""
import sys
from pathlib import Path

APP_DIR = Path(__file__).resolve().parent.parent / "YCLUSIVE" / "YCLUSIVE"
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from app import app  # noqa: E402, F401
