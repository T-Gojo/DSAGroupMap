import json
import os
from http.server import SimpleHTTPRequestHandler, HTTPServer

import requests


def load_env(path=".env"):
    if not os.path.exists(path):
        return
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            stripped = line.strip()
            if not stripped or stripped.startswith("#") or "=" not in stripped:
                continue
            key, value = stripped.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip())


class ProxyHandler(SimpleHTTPRequestHandler):
    you_endpoint = "https://api.you.com/v1/agents/runs"

    def do_POST(self):
        if self.path != "/api/run":
            self.send_error(404, "Not found")
            return

        content_length = int(self.headers.get("Content-Length", 0))
        raw_body = self.rfile.read(content_length) if content_length else b"{}"

        try:
            payload = json.loads(raw_body.decode("utf-8"))
        except json.JSONDecodeError:
            self.send_error(400, "Invalid JSON")
            return

        auth_header = self.headers.get("Authorization") or f"Bearer {os.environ.get('API_KEY', '')}"
        if not auth_header or not auth_header.lower().startswith("bearer "):
            self.send_error(400, "Missing Authorization bearer token")
            return

        # Ensure agent id is present, fallback to env
        payload.setdefault("agent", os.environ.get("AGENT_ID", ""))

        stream = bool(payload.get("stream"))

        try:
            resp = requests.post(
                self.you_endpoint,
                headers={
                    "Content-Type": "application/json",
                    "Authorization": auth_header,
                    "Accept": "text/event-stream" if stream else "application/json",
                },
                json=payload,
                stream=stream,
                timeout=90,
            )
        except requests.RequestException as exc:
            self.send_error(502, f"Upstream request failed: {exc}")
            return

        if stream:
            self.send_response(resp.status_code)
            self.send_header("Content-Type", "text/event-stream")
            self.send_header("Cache-Control", "no-cache")
            self.end_headers()
            for chunk in resp.iter_lines(chunk_size=1024, decode_unicode=True):
                if chunk:
                    self.wfile.write((chunk + "\n\n").encode("utf-8"))
                    self.wfile.flush()
            return

        body = resp.text or ""
        status = resp.status_code
        self.send_response(status)
        self.send_header("Content-Type", resp.headers.get("Content-Type", "application/json"))
        self.end_headers()
        self.wfile.write(body.encode("utf-8"))


def run(server_class=HTTPServer, handler_class=ProxyHandler, port=8000):
    load_env()
    server_address = ("", port)
    httpd = server_class(server_address, handler_class)
    print(f"Serving on http://localhost:{port}")
    httpd.serve_forever()


if __name__ == "__main__":
    run()
