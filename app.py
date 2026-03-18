from __future__ import annotations

from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS
from datetime import datetime, timezone
from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent
LOG_FILE = BASE_DIR / "data" / "rum_logs.jsonl"
STATIC_DIR = BASE_DIR / "static"

app = Flask(__name__, static_folder=str(STATIC_DIR))
CORS(app)


def append_log(entry: dict) -> None:
    LOG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with LOG_FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(entry) + "\n")


def load_logs() -> list[dict]:
    if not LOG_FILE.exists():
        return []

    rows: list[dict] = []
    with LOG_FILE.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                rows.append(json.loads(line))
            except json.JSONDecodeError:
                continue
    return rows


def percentile(values: list[float], p: float) -> float | None:
    if not values:
        return None
    ordered = sorted(values)
    index = int(round((p / 100) * (len(ordered) - 1)))
    return ordered[index]


@app.route("/")
def home():
    return send_from_directory(STATIC_DIR, "index.html")


@app.route("/dashboard")
def dashboard():
    return send_from_directory(STATIC_DIR, "dashboard.html")


@app.route("/rum", methods=["POST"])
def rum() -> tuple:
    data = request.get_json(force=True)

    log_entry = {
        "time_received": datetime.now(timezone.utc).isoformat(),
        "url": data.get("url"),
        "userAgent": data.get("userAgent"),
        "metrics": data.get("metrics", {}),
    }

    print(json.dumps(log_entry, indent=2))
    append_log(log_entry)

    return jsonify({"status": "ok"}), 200


@app.route("/results")
def results():
    return jsonify(load_logs())


@app.route("/summary")
def summary():
    data = load_logs()
    metric_names = ["ttfb", "fcp", "lcp", "cls", "inp", "domLoad", "pageLoad"]
    metrics_summary: dict[str, dict] = {}

    for name in metric_names:
        values = [row.get("metrics", {}).get(name) for row in data]
        numeric_values = [float(v) for v in values if isinstance(v, (int, float))]
        if not numeric_values:
            continue
        metrics_summary[name] = {
            "count": len(numeric_values),
            "min": min(numeric_values),
            "avg": round(sum(numeric_values) / len(numeric_values), 2),
            "p75": round(percentile(numeric_values, 75), 2),
            "max": max(numeric_values),
        }

    return jsonify({
        "total_samples": len(data),
        "metrics": metrics_summary,
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
