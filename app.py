'''from __future__ import annotations

import argparse
import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse
from typing import TypedDict

from scorer import ScamScorer
from utils import load_environment


# ==============================
# Data Model
# ==============================

class ScamAssessment(TypedDict):
    red_flags: list[str]
    scam_probability: int
    scam_category: str
    explanation: str
    safe_response: str


# ==============================
# Core Logic
# ==============================

def assess_message(message: str) -> ScamAssessment:
    if not isinstance(message, str) or not message.strip():
        raise ValueError("Message must be a non-empty string.")

    scorer = ScamScorer()
    return scorer.analyze(message.strip())


# ==============================
# CLI
# ==============================

def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Elderly Scam Alert Assistant"
    )
    parser.add_argument(
        "-m",
        "--message",
        help="Suspicious message text to analyze.",
    )
    parser.add_argument(
        "--web",
        action="store_true",
        help="Start local web UI instead of CLI mode.",
    )
    parser.add_argument(
        "--host",
        default="127.0.0.1",
    )
    parser.add_argument(
        "--port",
        type=int,
        default=8000,
    )
    return parser.parse_args(argv)


# ==============================
# Web UI HTML
# ==============================

def _web_ui_html() -> str:
    return """<!doctype html>
<html>
<head>
  <meta charset="utf-8"/>
  <title>Elderly Scam Alert</title>
</head>
<body style="font-family: Arial; padding: 40px;">
  <h2>Elderly Scam Alert Assistant</h2>
  <textarea id="message" rows="6" cols="60"></textarea><br><br>
  <button onclick="analyze()">Analyze</button>
  <pre id="result"></pre>

<script>
async function analyze(){
  const message = document.getElementById("message").value;

  const response = await fetch("/api/analyze", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({message})
  });

  const data = await response.json();
  document.getElementById("result").innerText =
    JSON.stringify(data, null, 2);
}
</script>
</body>
</html>
"""


# ==============================
# Web Server
# ==============================

def _start_web_server(host: str, port: int) -> None:

    class Handler(BaseHTTPRequestHandler):

        def _send_json(self, status: int, payload: dict):
            data = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            if urlparse(self.path).path != "/":
                self.send_response(404)
                self.end_headers()
                return

            body = _web_ui_html().encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_POST(self):
            if urlparse(self.path).path != "/api/analyze":
                self._send_json(404, {"error": "Not found"})
                return

            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length).decode("utf-8")

            try:
                parsed = json.loads(body)
            except json.JSONDecodeError:
                self._send_json(400, {"error": "Invalid JSON"})
                return

            message = parsed.get("message")
            if not isinstance(message, str) or not message.strip():
                self._send_json(400, {"error": "Message must be non-empty string"})
                return

            try:
                result = assess_message(message)
            except Exception as e:
                self._send_json(500, {"error": str(e)})
                return

            self._send_json(200, result)

        def log_message(self, *args):
            return

    server = ThreadingHTTPServer((host, port), Handler)
    print(f"Server running at http://{host}:{port}")
    server.serve_forever()


# ==============================
# Main
# ==============================

def main(argv: list[str] | None = None) -> int:
    load_environment()
    args = _parse_args(argv)

    if args.web:
        _start_web_server(args.host, args.port)
        return 0

    if not args.message:
        raise ValueError("Provide a message using --message")

    result = assess_message(args.message)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
'''



from __future__ import annotations

import argparse
import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse
from typing import TypedDict

from scorer import ScamScorer
from utils import load_environment


# ==============================
# Data Model
# ==============================

class ScamAssessment(TypedDict):
    red_flags: list[str]
    scam_probability: int
    scam_category: str
    explanation: str
    safe_response: str


# ==============================
# Core Logic
# ==============================

def assess_message(message: str) -> ScamAssessment:
    if not isinstance(message, str) or not message.strip():
        raise ValueError("Message must be a non-empty string.")

    scorer = ScamScorer()
    return scorer.analyze(message.strip())


# ==============================
# CLI
# ==============================

def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Elderly Scam Alert Assistant"
    )
    parser.add_argument("-m", "--message", help="Suspicious message text to analyze.")
    parser.add_argument("--web", action="store_true", help="Start local web UI.")
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8000)
    return parser.parse_args(argv)


# ==============================
# Modern UI (Only This Changed)
# ==============================

def _web_ui_html() -> str:
    return """<!doctype html>
<html>
<head>
<meta charset="utf-8"/>
<title>Elderly Scam Alert Assistant</title>
<style>
body {
  margin: 0;
  font-family: system-ui, -apple-system, Segoe UI, Roboto, sans-serif;
  background: linear-gradient(135deg, #0f172a, #1e293b);
  color: #f1f5f9;
  padding: 40px;
}

.container {
  max-width: 900px;
  margin: auto;
}

h2 {
  font-size: 28px;
  margin-bottom: 20px;
}

textarea {
  width: 100%;
  padding: 16px;
  border-radius: 12px;
  border: none;
  background: #1e293b;
  color: white;
  font-size: 16px;
  resize: vertical;
}

button {
  margin-top: 15px;
  padding: 12px 24px;
  border-radius: 12px;
  border: none;
  background: #3b82f6;
  color: white;
  font-size: 15px;
  cursor: pointer;
  transition: 0.2s ease;
}

button:hover {
  background: #2563eb;
}

.card {
  margin-top: 30px;
  padding: 20px;
  border-radius: 16px;
  background: #111827;
  display: none;
}

.meter {
  height: 16px;
  background: #334155;
  border-radius: 20px;
  margin-top: 10px;
  overflow: hidden;
}

.fill {
  height: 100%;
  width: 0%;
  transition: width 0.6s ease;
}

.low { background: #22c55e; }
.medium { background: #f59e0b; }
.high { background: #ef4444; }

.badge {
  margin-top: 10px;
  padding: 6px 14px;
  border-radius: 20px;
  display: inline-block;
  font-weight: bold;
}

.badge.low { background: #064e3b; }
.badge.medium { background: #78350f; }
.badge.high { background: #7f1d1d; }

.section {
  margin-top: 20px;
}

.section h4 {
  margin-bottom: 6px;
}
</style>
</head>
<body>

<div class="container">
<h2>🛡 Elderly Scam Alert Assistant</h2>

<textarea id="message" rows="5" placeholder="Paste suspicious message here..."></textarea>
<button onclick="analyze()">Analyze Message</button>

<div class="card" id="resultCard">
  <div class="section">
    <h4>Scam Probability</h4>
    <div id="probText"></div>
    <div class="meter">
      <div id="meterFill" class="fill"></div>
    </div>
    <div id="riskBadge" class="badge"></div>
  </div>

  <div class="section">
    <h4>Category</h4>
    <div id="category"></div>
  </div>

  <div class="section">
    <h4>Red Flags</h4>
    <ul id="flags"></ul>
  </div>

  <div class="section">
    <h4>Explanation</h4>
    <div id="explanation"></div>
  </div>

  <div class="section">
    <h4>Safe Response</h4>
    <div id="safe"></div>
  </div>
</div>
</div>

<script>
async function analyze(){
  const message = document.getElementById("message").value;

  if(!message.trim()){
    alert("Please enter a message.");
    return;
  }

  const response = await fetch("/api/analyze", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({message})
  });

  const data = await response.json();

  document.getElementById("resultCard").style.display = "block";
  document.getElementById("probText").innerText =
    data.scam_probability + "%";

  const fill = document.getElementById("meterFill");
  fill.style.width = data.scam_probability + "%";

  let level = "low";
  if(data.scam_probability >= 70){
    level = "high";
  } else if(data.scam_probability >= 40){
    level = "medium";
  }

  fill.className = "fill " + level;

  const badge = document.getElementById("riskBadge");
  badge.className = "badge " + level;
  badge.innerText = level.toUpperCase() + " RISK";

  document.getElementById("category").innerText = data.scam_category;
  document.getElementById("explanation").innerText = data.explanation;
  document.getElementById("safe").innerText = data.safe_response;

  const ul = document.getElementById("flags");
  ul.innerHTML = "";
  data.red_flags.forEach(flag => {
    const li = document.createElement("li");
    li.innerText = flag;
    ul.appendChild(li);
  });
}
</script>

</body>
</html>
"""


# ==============================
# Web Server
# ==============================

def _start_web_server(host: str, port: int) -> None:

    class Handler(BaseHTTPRequestHandler):

        def _send_json(self, status: int, payload: dict):
            data = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers()
            self.wfile.write(data)

        def do_GET(self):
            if urlparse(self.path).path != "/":
                self.send_response(404)
                self.end_headers()
                return

            body = _web_ui_html().encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_POST(self):
            if urlparse(self.path).path != "/api/analyze":
                self._send_json(404, {"error": "Not found"})
                return

            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length).decode("utf-8")

            try:
                parsed = json.loads(body)
            except json.JSONDecodeError:
                self._send_json(400, {"error": "Invalid JSON"})
                return

            message = parsed.get("message")
            if not isinstance(message, str) or not message.strip():
                self._send_json(400, {"error": "Message must be non-empty string"})
                return

            try:
                result = assess_message(message)
            except Exception as e:
                self._send_json(500, {"error": str(e)})
                return

            self._send_json(200, result)

        def log_message(self, *args):
            return

    server = ThreadingHTTPServer((host, port), Handler)
    print(f"Server running at http://{host}:{port}")
    server.serve_forever()


# ==============================
# Main
# ==============================

def main(argv: list[str] | None = None) -> int:
    load_environment()
    args = _parse_args(argv)

    if args.web:
        _start_web_server(args.host, args.port)
        return 0

    if not args.message:
        raise ValueError("Provide a message using --message")

    result = assess_message(args.message)
    print(json.dumps(result, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())