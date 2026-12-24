
from flask import Flask, jsonify, request
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address
from database import initialize_database, record_event, get_statistics

app = Flask(
    __name__,
    static_folder="static",
    static_url_path="/static"
)

limiter = Limiter(
    get_remote_address,
    app=app,
    default_limits=["60 per minute"]
)

initialize_database()


@app.route("/")
def home():
    return app.send_static_file("index.html")


@app.route("/api/health")
def health():
    return jsonify({
        "status": "online",
        "application": "SocialConnect Training"
    })


@app.route("/api/training-event", methods=["POST"])
@limiter.limit("10 per minute")
def training_event():
    data = request.get_json(silent=True) or {}

    event = data.get("event")

    allowed = {
        "training_started",
        "quiz_answered",
        "training_completed"
    }

    if event not in allowed:
        return jsonify({
            "error": "Invalid event"
        }), 400

    record_event(event)

    return jsonify({
        "success": True
    })


@app.route("/api/admin/stats")
def admin_stats():
    # Keep statistics private until administrator
    # authentication is configured.
    return jsonify({
        "error": "Admin authentication not configured"
    }), 403


if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
