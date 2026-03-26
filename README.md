# Distributed API Guard 🚀

A lightweight distributed API validation and automation framework built with async Python.

## Features
- Async parallel API testing
- Retry with backoff
- Schema validation (Pydantic)
- Config-driven test definitions
- JSON + HTML reporting
- Mock API for local testing

## Run Locally

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

uvicorn mock_api:app --reload
python cli.py