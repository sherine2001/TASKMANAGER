"""Flask API — routes only, no business logic here."""
import logging, os
from flask import Flask, request, jsonify
from flask_cors import CORS
import models, schemas

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s — %(message)s",
)
logger = logging.getLogger(__name__)

app = Flask(__name__)
CORS(app)


def err(msg: str, code: int):
    logger.warning("Client error %s: %s", code, msg)
    return jsonify({"error": msg}), code


@app.route("/tasks", methods=["GET"])
def list_tasks():
    return jsonify(models.get_all_tasks())


@app.route("/tasks", methods=["POST"])
def add_task():
    payload, error = schemas.validate_create_task(request.get_json(silent=True) or {})
    if error:
        return err(error, 400)
    return jsonify(models.create_task(payload.title, payload.priority)), 201


@app.route("/tasks/<int:tid>", methods=["PATCH"])
def toggle_task(tid):
    task = models.toggle_task(tid)
    if task is None:
        return err(f"Task {tid} not found", 404)
    return jsonify(task)


@app.route("/tasks/<int:tid>", methods=["DELETE"])
def delete_task(tid):
    found = models.delete_task(tid)
    if not found:
        return err(f"Task {tid} not found", 404)
    return "", 204


@app.errorhandler(404)
def not_found(e):
    return err("Route not found", 404)


@app.errorhandler(500)
def server_error(e):
    logger.exception("Unhandled error")
    return err("Internal server error", 500)


if __name__ == "__main__":
    models.init_db()
    app.run(debug=True, port=5000)