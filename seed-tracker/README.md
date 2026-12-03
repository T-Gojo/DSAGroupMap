# Seed Tracker (NocoDB)

Lightweight, UI-based seed-data tracker you can run locally via Docker. Ships with NocoDB (open-source Airtable alternative) plus a small Python helper that can auto-generate seed rows with an LLM or a local fallback.

## Quick start
1) From repo root, start NocoDB:
   ```
   docker compose -f seed-tracker/docker-compose.yml up -d
   ```
2) Open `http://127.0.0.1:9080/` and create the initial admin user (first-run signup screen).
3) Create a project and a table (e.g., project slug `seedproj`, table name `Items` with columns you need).
4) In NocoDB, generate a personal token (`Profile → Tokens`). Copy it.

## Seeding with the helper script
Install deps once:
```
cd seed-tracker
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
```

Set env (copy `.env.example` to `.env` and fill in, or export manually):
- `NC_BASE_URL` (default `http://127.0.0.1:9080/`)
- `NC_TOKEN` (your personal token from NocoDB)
- Either:
  - `NC_TABLE_ID` (preferred; from the table API docs in NocoDB), **or**
  - `NC_PROJECT_SLUG` + `NC_TABLE_NAME` (slug + table name, slower inserts but no table id needed)
- Optional for AI fill: `OPENAI_API_KEY` and `OPENAI_MODEL` (default `gpt-4o-mini`)

Run (AI-assisted, 5 rows):
```
cd seed-tracker
. .venv/bin/activate
python seed_ai_fill.py --rows 5
```

Run with a custom template (must match your table columns):
```
python seed_ai_fill.py --rows 5 --template '{"name":"","description":"","status":"","tags":[]}'
```

Run in offline/fallback mode (no AI):
```
python seed_ai_fill.py --rows 5 --no-llm
```

## Import Excel/CSV via command
Place your file in `seed-tracker/import/` (already copied example: `import/All_in_one_URLS_prasanna.xlsx`). Then run:
```
cd seed-tracker
. .venv/bin/activate
python import_excel_to_nocodb.py --file import/All_in_one_URLS_prasanna.xlsx
```
This uses `NC_TABLE_ID` if set; otherwise `NC_PROJECT_SLUG` + `NC_TABLE_NAME`. Add `--limit 5` to dry-run a small batch; adjust `--chunk-size` (default 100) for large files.

## How the script targets your table
- If `NC_TABLE_ID` is set, it uses the v2 bulk endpoint: `POST /api/v2/tables/{tableId}/records`.
- Otherwise it falls back to v1 row-by-row inserts: `POST /api/v1/db/data/v1/{projectSlug}/{tableName}`.
- Auth header: `xc-token: <NC_TOKEN>`.

## Changing defaults
- Ports/credentials: edit `seed-tracker/docker-compose.yml`.
- Persisted data lives in the `nc_data` Docker volume (SQLite file inside).
- For Postgres/MySQL instead of SQLite, set `NC_DB` and related vars per NocoDB docs.

## Troubleshooting
- 401 errors: regenerate token and ensure `NC_TOKEN` is exported.
- 404 on inserts: ensure project slug/table name (v1) or table id (v2) is correct.
- To tail logs: `docker logs -f seed-tracker-nocodb`.

