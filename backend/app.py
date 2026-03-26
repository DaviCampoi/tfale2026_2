from flask import Flask, jsonify
import os
import time
import random

app = Flask(__name__)
instance_id = os.environ.get("INSTANCE_ID", "backend")

@app.route("/api/info")
def info():
    delay = random.uniform(0.1, 0.5)
    time.sleep(delay)
    return jsonify({"instance_id": instance_id, "delay": delay})

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)