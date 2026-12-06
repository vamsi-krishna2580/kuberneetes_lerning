import urllib.request
import concurrent.futures
import time

URL = "http://127.0.0.1:64125/heavy?limit=500000"

USERS = 10
REQUESTS = 20

def send_request(i):
    start = time.perf_counter()

    try:
        with urllib.request.urlopen(URL, timeout=120) as response:
            response.read()

        elapsed = time.perf_counter() - start
        print(f"Request {i}: {elapsed:.2f}s")
        return elapsed

    except Exception as e:
        print(f"Request {i} failed: {e}")
        return None

start = time.perf_counter()

with concurrent.futures.ThreadPoolExecutor(
    max_workers=USERS
) as executor:
    results = list(executor.map(
        send_request, range(1, REQUESTS + 1)
    ))

total = time.perf_counter() - start
success = [r for r in results if r is not None]

print("\n--- LOAD TEST RESULTS ---")
print("Concurrent users:", USERS)
print("Total requests:", REQUESTS)
print("Successful:", len(success))
print("Failed:", REQUESTS - len(success))
print("Total time:", round(total, 2), "seconds")
print("Throughput:", round(len(success) / total, 2), "req/s")

if success:
    print("Average response:", round(sum(success) / len(success), 2), "seconds")