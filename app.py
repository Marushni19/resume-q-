"""Application entry point for the Resume Embedding & Profile AI Assistant."""

from __future__ import annotations

import argparse
import os
from pathlib import Path

import uvicorn

from backend.routes import create_app

BASE_DIR = Path(__file__).resolve().parent
app = create_app(BASE_DIR)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run the Resume Embedding & Personal Profile AI Assistant web server."
    )
    parser.add_argument("--host", default=os.environ.get("HOST", "127.0.0.1"))
    parser.add_argument(
        "--port", type=int, default=int(os.environ.get("PORT", "8000"))
    )
    args = parser.parse_args()
    uvicorn.run(app, host=args.host, port=args.port, log_level="info")


if __name__ == "__main__":
    main()
