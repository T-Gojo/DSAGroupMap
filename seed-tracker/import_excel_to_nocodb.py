#!/usr/bin/env python3
"""
Import an Excel/CSV file into NocoDB via API.

Environment (use .env as in seed_ai_fill.py):
  NC_BASE_URL=http://127.0.0.1:9080/
  NC_TOKEN=your_personal_token
  NC_TABLE_ID=tbl_xxx           # preferred (v2 bulk)
  # or:
  # NC_PROJECT_SLUG=seedproj
  # NC_TABLE_NAME=Items
Usage:
  python import_excel_to_nocodb.py --file import/All_in_one_URLS_prasanna.xlsx
"""
import argparse
import math
import os
import sys
from typing import Any, Dict, List

import pandas as pd
import requests


def load_rows(path: str, limit: int | None = None) -> List[Dict[str, Any]]:
    df = pd.read_excel(path) if path.lower().endswith(".xlsx") else pd.read_csv(path)
    if limit:
        df = df.head(limit)
    # Convert NaN to None
    records = df.where(pd.notnull(df), None).to_dict(orient="records")
    return records


def chunked(items: List[Dict[str, Any]], size: int) -> List[List[Dict[str, Any]]]:
    return [items[i : i + size] for i in range(0, len(items), size)]


def send_v2(base_url: str, table_id: str, token: str, rows: List[Dict[str, Any]], chunk_size: int = 100) -> None:
    url = f"{base_url.rstrip('/')}/api/v2/tables/{table_id}/records"
    headers = {"xc-token": token, "Content-Type": "application/json"}
    for chunk in chunked(rows, chunk_size):
        resp = requests.post(url, headers=headers, json={"records": chunk}, timeout=120)
        if resp.status_code >= 300:
            raise SystemExit(f"v2 insert failed ({resp.status_code}): {resp.text}")


def send_v1(base_url: str, project_slug: str, table_name: str, token: str, rows: List[Dict[str, Any]]) -> None:
    url = f"{base_url.rstrip('/')}/api/v1/db/data/v1/{project_slug}/{table_name}"
    headers = {"xc-token": token, "Content-Type": "application/json"}
    for idx, row in enumerate(rows, start=1):
        resp = requests.post(url, headers=headers, json=row, timeout=60)
        if resp.status_code >= 300:
            raise SystemExit(f"v1 insert failed at row {idx} ({resp.status_code}): {resp.text}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Import Excel/CSV into NocoDB.")
    parser.add_argument("--file", required=True, help="Path to Excel/CSV file")
    parser.add_argument("--limit", type=int, help="Limit number of rows (for testing)")
    parser.add_argument("--chunk-size", type=int, default=100, help="Bulk chunk size for v2 (default: 100)")
    args = parser.parse_args()

    base_url = os.environ.get("NC_BASE_URL", "http://127.0.0.1:9080/")
    token = os.environ.get("NC_TOKEN")
    table_id = os.environ.get("NC_TABLE_ID")
    project_slug = os.environ.get("NC_PROJECT_SLUG")
    table_name = os.environ.get("NC_TABLE_NAME")

    if not token:
        raise SystemExit("NC_TOKEN is required.")
    if not table_id and not (project_slug and table_name):
        raise SystemExit("Provide NC_TABLE_ID or both NC_PROJECT_SLUG and NC_TABLE_NAME.")

    rows = load_rows(args.file, args.limit)
    if not rows:
        raise SystemExit("No rows found in the file.")

    print(f"Preparing to insert {len(rows)} row(s) from {args.file}...")
    if table_id:
        send_v2(base_url, table_id, token, rows, chunk_size=args.chunk_size)
    else:
        send_v1(base_url, project_slug, table_name, token, rows)

    print(f"Inserted {len(rows)} row(s) into NocoDB.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(1)

