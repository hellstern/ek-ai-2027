#!/bin/sh
cd "$(dirname "$0")/.." && exec .venv/bin/python cli.py configure "$@"
