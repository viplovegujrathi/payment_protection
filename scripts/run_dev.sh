#!/usr/bin/env bash
export PYTHONPATH="${PYTHONPATH:-.}/src"
uvicorn app.api.server:app --reload --host 0.0.0.0 --port 8000