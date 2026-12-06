
from flask import Flask, jsonify, request
import math
import time
import socket
import os

app = Flask(__name__)


def is_prime(n):
    if n < 2:
        return False

    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False

    return True


@app.route("/")
def home():
    return jsonify({
        "message": "Heavy Load Application Running",
        "server": socket.gethostname(),
        "pid": os.getpid()
    })


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})


@app.route("/heavy")
def heavy():
    limit = request.args.get("limit", 100000, type=int)
    limit = max(2, min(limit, 1000000))

    start = time.perf_counter()

    count = sum(
        1 for n in range(2, limit + 1)
        if is_prime(n)
    )

    elapsed = time.perf_counter() - start

    return jsonify({
        "server": socket.gethostname(),
        "pid": os.getpid(),
        "limit": limit,
        "prime_count": count,
        "processing_time_seconds": round(elapsed, 4)
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
