from __future__ import annotations

from flask import Flask, jsonify, request

from shared.config import get_settings


settings = get_settings()
app = Flask(__name__)


@app.get("/health")
def health() -> tuple[dict, int]:
    return {"status": "ok"}, 200


@app.post("/broadcast")
def broadcast() -> tuple[dict, int]:
    """
    Minimal placeholder endpoint.
    Later, Discord/Telegram bots can poll or receive webhooks from here.
    """
    data = request.get_json(silent=True) or {}
    message = data.get("message", "")
    topic = data.get("topic", "general")
    # For now, just echo back what we received.
    return jsonify({"received": True, "message": message, "topic": topic}), 200


def main() -> None:
    app.run(host=settings.flask_host, port=settings.flask_port, debug=True)


if __name__ == "__main__":
    main()

