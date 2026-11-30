import os
from flask import Flask, render_template, request, jsonify
from healthcare_engine import generate_response

app = Flask(__name__)

@app.after_request
def add_no_cache_headers(response):
    # Avoid stale HTML/JS during prototype updates.
    if request.path == "/" or request.path.startswith("/static/"):
        response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
        response.headers["Pragma"] = "no-cache"
        response.headers["Expires"] = "0"
    return response

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/health", methods=["GET"])
def health_check():
    return jsonify({"status": "running", "application": "Arogya Saarathi", "version": "2.0"})

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON request"}), 400

    message = data.get("message", "")
    language = data.get("language", "en-IN")
    context = data.get("context", {})

    if not isinstance(message, str) or not message.strip() or len(message) > 1000:
        return jsonify({"error": "Enter a message between 1 and 1000 characters"}), 400
    if not isinstance(language, str):
        language = "en-IN"
    if not isinstance(context, dict):
        context = {}

    return jsonify(generate_response(message.strip(), language, context))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "3000"))
    app.run(host="0.0.0.0", port=port, debug=False)
