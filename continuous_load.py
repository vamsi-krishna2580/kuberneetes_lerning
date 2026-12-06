
import urllib.request
import concurrent.futures
import time
import json
import threading
from collections import Counter

URL = "http://127.0.0.1:40385/heavy?limit=500000"

USERS = 10
DURATION = 300

deadline = time.monotonic() + DURATION
lock = threading.Lock()
servers = Counter()
successful = 0
failed = 0

def worker(user):
    global successful, failed

    while time.monotonic() < deadline:
        start = time.perf_counter()

        try:
            with urllib.request.urlopen(URL, timeout=120) as response:
                data = json.loads(response.read())

            elapsed = time.perf_counter() - start

            with lock:
                successful += 1
                servers[data["server"]] += 1
                print(
                    f"User {user} | "
                    f"Pod: {data['server']} | "
                    f"Time: {elapsed:.2f}s",
                    flush=True
                )

        except Exception as e:
            with lock:
                failed += 1
                print(f"User {user}: {e}")

            time.sleep(1)

print("Continuous load test started")
print(f"Users: {USERS}")
print(f"Duration: {DURATION} seconds")

with concurrent.futures.ThreadPoolExecutor(max_workers=USERS) as pool:
    list(pool.map(worker, range(1, USERS + 1)))

print("\n--- FINAL RESULTS ---")
print("Successful:", successful)
print("Failed:", failed)

print("\nRequests handled by each pod:")

for server, count in servers.items():
    print(server, ":", count)
