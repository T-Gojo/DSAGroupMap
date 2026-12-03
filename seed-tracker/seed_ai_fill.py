#!/usr/bin/env python3
"""
Seed helper: generates rows (optionally via OpenAI) and inserts into NocoDB.

Supports two modes:
1) v2 bulk insert when NC_TABLE_ID is provided.
2) v1 per-row insert when NC_PROJECT_SLUG and NC_TABLE_NAME are provided.
"""
import argparse
import json
import os
import sys
from typing import Any, Dict, List

import requests


def load_template(args: argparse.Namespace) -> Dict[str, Any]:
    if args.template:
        return json.loads(args.template)
    if args.template_file:
        with open(args.template_file, "r", encoding="utf-8") as f:
            return json.load(f)
    # Default shape; adjust to your table columns
    return {
        "name": "Sample Item",
        "description": "Seed data row",
        "status": "draft",
        "tags": ["seed"],
    }


def fallback_rows(template: Dict[str, Any], count: int) -> List[Dict[str, Any]]:
    def generate_value(val: Any, idx: int) -> Any:
        if isinstance(val, str):
            base = val if val.strip() else "item"
            return f"{base} {idx+1}"
        if isinstance(val, bool):
            return bool(idx % 2)
        if isinstance(val, (int, float)):
            return val + idx + 1
        if isinstance(val, list):
            if val:
                return val
            return [f"tag-{idx+1}"]
        if isinstance(val, dict):
            return {k: generate_value(v, idx) for k, v in val.items()}
        return val

    rows = []
    for i in range(count):
        rows.append({k: generate_value(v, i) for k, v in template.items()})
    return rows


def generate_with_openai(template: Dict[str, Any], count: int, model: str, api_key: str) -> List[Dict[str, Any]]:
    prompt = (
        "Generate realistic seed data rows matching this JSON template.\n"
        "Keep keys unchanged and keep types compatible.\n"
        f"Template: {json.dumps(template)}\n"
        f"Number of rows: {count}\n"
        "Return ONLY a JSON array of objects. No prose."
    )
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
    }
    body = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.2,
    }
    resp = requests.post("https://api.openai.com/v1/chat/completions", headers=headers, json=body, timeout=60)
    resp.raise_for_status()
    content = resp.json()["choices"][0]["message"]["content"]
    data = json.loads(content)
    if not isinstance(data, list):
        raise ValueError("OpenAI response was not a JSON array")
    return data


def send_rows_v2(base_url: str, table_id: str, token: str, rows: List[Dict[str, Any]]) -> None:
    url = f"{base_url.rstrip('/')}/api/v2/tables/{table_id}/records"
    headers = {"xc-token": token, "Content-Type": "application/json"}
    payload = {"records": rows}
    resp = requests.post(url, headers=headers, json=payload, timeout=60)
    if resp.status_code >= 300:
        raise SystemExit(f"v2 insert failed ({resp.status_code}): {resp.text}")


def send_rows_v1(base_url: str, project_slug: str, table_name: str, token: str, rows: List[Dict[str, Any]]) -> None:
    url = f"{base_url.rstrip('/')}/api/v1/db/data/v1/{project_slug}/{table_name}"
    headers = {"xc-token": token, "Content-Type": "application/json"}
    for idx, row in enumerate(rows, start=1):
        resp = requests.post(url, headers=headers, json=row, timeout=30)
        if resp.status_code >= 300:
            raise SystemExit(f"v1 insert failed at row {idx} ({resp.status_code}): {resp.text}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Seed NocoDB with AI-generated or fallback rows.")
    parser.add_argument("--rows", "-n", type=int, default=5, help="Number of rows to insert (default: 5)")
    parser.add_argument("--template", help="Inline JSON template string matching your table columns")
    parser.add_argument("--template-file", help="Path to JSON template file")
    parser.add_argument("--no-llm", action="store_true", help="Skip OpenAI and use deterministic fallback values")
    parser.add_argument("--dry-run", action="store_true", help="Generate rows but do not insert")
    args = parser.parse_args()

    base_url = os.environ.get("NC_BASE_URL", "http://localhost:8080")
    token = os.environ.get("NC_TOKEN")
    table_id = os.environ.get("NC_TABLE_ID")
    project_slug = os.environ.get("NC_PROJECT_SLUG")
    table_name = os.environ.get("NC_TABLE_NAME")
    openai_key = os.environ.get("OPENAI_API_KEY")
    openai_model = os.environ.get("OPENAI_MODEL", "gpt-4o-mini")

    if not table_id and not (project_slug and table_name):
        raise SystemExit("Provide NC_TABLE_ID or both NC_PROJECT_SLUG and NC_TABLE_NAME.")

    template = load_template(args)

    use_llm = bool(openai_key) and not args.no_llm
    if use_llm:
        try:
            rows = generate_with_openai(template, args.rows, openai_model, openai_key)
        except Exception as exc:  # pragma: no cover - resilience over strictness
            print(f"[warn] OpenAI generation failed ({exc}); falling back to deterministic rows.")
            rows = fallback_rows(template, args.rows)
    else:
        rows = fallback_rows(template, args.rows)

    if args.dry_run:
        print(json.dumps(rows, indent=2))
        return

    if not token:
        raise SystemExit("NC_TOKEN is required to insert data.")

    if table_id:
        send_rows_v2(base_url, table_id, token, rows)
    else:
        send_rows_v1(base_url, project_slug, table_name, token, rows)

    print(f"Inserted {len(rows)} row(s) into NocoDB.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(1)

