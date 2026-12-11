#!/usr/bin/env python3
"""Last Living Mind – lokaler Server.

Liefert den Ordner aus (index.html, fragen.md, modell.md) und
reicht Modell-Anfragen unter /api/* an Ollama, Claude oder eine andere
OpenAI-kompatible API weiter. Schlüssel stehen nur in config.local.json.

Start:  python3 server.py   →   http://localhost:8030
Nur Standardbibliothek (Python 3.9+).
"""

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer

ROOT = os.path.dirname(os.path.abspath(__file__))
PORT = int(os.environ.get("PORT", "8030"))
HOST = "127.0.0.1"  # nur lokal: der Proxy trägt API-Schlüssel
CONFIG_FILE = os.path.join(ROOT, "config.local.json")
TIMEOUT_S = 180
MAX_BODY = 200_000

CLAUDE_URL = "https://api.anthropic.com/v1/messages"
CLAUDE_VERSION = "2026-10-21"
# Das Budget umfasst bei Opus auch Gedanken, die nicht ausgegeben werden.
CLAUDE_MAX_TOKENS = 2048

DEFAULTS = {
    "lokal": {"base": "http://localhost:11434/v1", "key": ""},
    "claude": {"key": "", "model": "claude-sonnet-5-5"},
    "andere": {"base": "", "key": ""},
}


def load_config():
    """Liest config.local.json bei jeder Anfrage neu, damit Änderungen ohne Neustart gelten."""
    config = json.loads(json.dumps(DEFAULTS))
    try:
        with open(CONFIG_FILE, encoding="utf-8") as fh:
            for name, values in json.load(fh).items():
                if name in config and isinstance(values, dict):
                    config[name].update({k: str(v) for k, v in values.items()})
    except FileNotFoundError:
        pass
    except (OSError, ValueError) as err:
        print(f"config.local.json nicht lesbar: {err}", file=sys.stderr)
    if not config["claude"]["key"]:
        config["claude"]["key"] = os.environ.get("ANTHROPIC_API_KEY", "")
    return config


def provider_ready(name, values):
    if name == "lokal":
        return bool(values["base"])
    if name == "claude":
        return bool(values["key"])
    return bool(values["base"] and values["key"])


def post_json(url, body, headers):
    request = urllib.request.Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        headers={"content-type": "application/json", **headers},
        method="POST",
    )
    with urllib.request.urlopen(request, timeout=TIMEOUT_S) as response:
        return json.loads(response.read().decode("utf-8"))


def get_json(url, headers):
    request = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(request, timeout=10) as response:
        return json.loads(response.read().decode("utf-8"))


def bearer(key):
    return {"authorization": f"Bearer {key}"} if key else {}


def ask_openai(values, model, system, messages, want_json):
    body = {
        "model": model,
        "messages": [{"role": "system", "content": system}, *messages],
        "stream": False,
    }
    if want_json:
        body["response_format"] = {"type": "json_object"}
    data = post_json(values["base"].rstrip("/") + "/chat/completions", body, bearer(values["key"]))
    return data["choices"][0]["message"]["content"] or ""


def ask_claude(values, model, system, messages):
    body = {
        "model": model,
        "max_tokens": CLAUDE_MAX_TOKENS,
        "system": system,
        "messages": messages,
    }
    headers = {
        "x-api-key": values["key"],
        "anthropic-version": CLAUDE_VERSION,
    }
    data = post_json(CLAUDE_URL, body, headers)
    if data.get("stop_reason") == "refusal":
        raise ValueError("claude hat die anfrage abgelehnt (refusal)")
    text = "".join(block.get("text", "") for block in data.get("content", []) if block.get("type") == "text")
    if data.get("stop_reason") == "max_tokens" and not text.strip():
        raise ValueError("claude hat das tokenbudget vor der textausgabe verbraucht")
    return text


def list_models(name, values):
    if name == "claude":
        data = get_json("https://api.anthropic.com/v1/models", {
            "x-api-key": values["key"], "anthropic-version": CLAUDE_VERSION,
        })
    else:
        data = get_json(values["base"].rstrip("/") + "/models", bearer(values["key"]))
    return sorted(item["id"] for item in data.get("data", []))


class Handler(SimpleHTTPRequestHandler):
    extensions_map = {**SimpleHTTPRequestHandler.extensions_map, ".md": "text/markdown; charset=utf-8"}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def end_headers(self):
        # .md-Dateien sollen nach dem Bearbeiten sofort gelten.
        self.send_header("cache-control", "no-store")
        super().end_headers()

    def send_json(self, status, payload):
        raw = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("content-type", "application/json; charset=utf-8")
        self.send_header("content-length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self):
        # config.local.json, .git und andere versteckte Pfade nie ausliefern.
        parts = urllib.parse.unquote(self.path.split("?")[0]).split("/")
        if any(part.startswith(".") for part in parts) or "config.local.json" in parts:
            self.send_error(404)
            return
        if self.path == "/api/config":
            config = load_config()
            self.send_json(200, {name: {"ready": provider_ready(name, values)} for name, values in config.items()})
            return
        if self.path.startswith("/api/models?provider="):
            name = self.path.split("=", 1)[1]
            config = load_config()
            if name not in config or not provider_ready(name, config[name]):
                self.send_json(400, {"error": "provider nicht eingerichtet"})
                return
            try:
                self.send_json(200, {"models": list_models(name, config[name])})
            except (urllib.error.URLError, OSError, ValueError, KeyError) as err:
                self.send_json(502, {"error": f"modelle nicht abrufbar: {err}"})
            return
        super().do_GET()

    def do_POST(self):
        if self.path != "/api/llm":
            self.send_error(404)
            return
        try:
            length = int(self.headers.get("content-length", "0"))
            if not 0 < length <= MAX_BODY:
                raise ValueError("anfrage zu groß oder leer")
            payload = json.loads(self.rfile.read(length).decode("utf-8"))
            name = payload["provider"]
            model = str(payload.get("model", "")) if name == "claude" else str(payload["model"])
            system = str(payload["system"])
            messages = [{"role": m["role"], "content": str(m["content"])} for m in payload["messages"]]
            if any(m["role"] not in ("user", "assistant") for m in messages):
                raise ValueError("ungültige rolle")
        except (ValueError, KeyError, TypeError) as err:
            self.send_json(400, {"error": f"ungültige anfrage: {err}"})
            return

        config = load_config()
        if name not in config or not provider_ready(name, config[name]):
            self.send_json(400, {"error": f"provider {name} nicht eingerichtet"})
            return

        try:
            if name == "claude":
                text = ask_claude(config[name], model or config[name]["model"], system, messages)
            else:
                text = ask_openai(config[name], model, system, messages, bool(payload.get("json")))
            self.send_json(200, {"text": text})
        except urllib.error.HTTPError as err:
            detail = err.read().decode("utf-8", "replace")[:400]
            self.send_json(502, {"error": f"{name}: http {err.code} {detail}"})
        except (urllib.error.URLError, OSError, ValueError, KeyError, IndexError) as err:
            self.send_json(502, {"error": f"{name}: {err}"})

    def log_message(self, fmt, *args):
        if self.path.startswith("/api/"):
            super().log_message(fmt, *args)


def main():
    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"Last Living Mind läuft auf http://localhost:{PORT}  (beenden: ctrl+c)")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
