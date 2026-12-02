import os
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
@app.route('/app')
def home():
    return jsonify({
        "message": "Hello from Dockerized Python App!",
        "environment": os.environ.get("APP_ENV", "local"),
        "feature_flag": os.environ.get("ENABLE_METRICS", "false")
    })


@app.route('/health')
def health():
    return jsonify({
        "status": "healthy"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)