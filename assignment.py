import threading
import time
import requests

# new.py
# Download multiple web pages concurrently using threading and requests
# Compare concurrent (threading) vs sequential download times


URLS = [
    "https://www.python.org",
    "https://www.google.com",
    "https://www.github.com",
    "https://www.stackoverflow.com",
    "https://www.reddit.com",
    "https://www.wikipedia.org",
    "https://www.microsoft.com",
    "https://www.yahoo.com",
]

REQUEST_TIMEOUT = 10.0  # seconds


def fetch(url, results, lock):
    try:
        r = requests.get(url, timeout=REQUEST_TIMEOUT)
        status = r.status_code
    except Exception as e:
        status = f"ERROR: {e}"
    # store result and print (printing inside threads is fine)
    with lock:
        results.append((url, status))
        print(f"{url} -> {status}")


def download_concurrent(urls):
    print("\nStarting concurrent download with threads...")
    start = time.perf_counter()
    threads = []
    results = []
    lock = threading.Lock()
    for url in urls:
        t = threading.Thread(target=fetch, args=(url, results, lock))
        t.start()
        threads.append(t)
    for t in threads:
        t.join()
    elapsed = time.perf_counter() - start
    print(f"Concurrent finished in {elapsed:.2f} seconds\n")
    return elapsed, results


def download_sequential(urls):
    print("Starting sequential download...")
    start = time.perf_counter()
    results = []
    for url in urls:
        try:
            r = requests.get(url, timeout=REQUEST_TIMEOUT)
            status = r.status_code
        except Exception as e:
            status = f"ERROR: {e}"
        results.append((url, status))
        print(f"{url} -> {status}")
    elapsed = time.perf_counter() - start
    print(f"Sequential finished in {elapsed:.2f} seconds\n")
    return elapsed, results


if __name__ == "__main__":
    # First run sequentially, then concurrently and compare
    seq_time, seq_results = download_sequential(URLS)
    conc_time, conc_results = download_concurrent(URLS)

    # Simple comparison
    speedup = seq_time / conc_time if conc_time > 0 else float("inf")
    print(f"Sequential time: {seq_time:.2f} s")
    print(f"Concurrent time: {conc_time:.2f} s")
    print(f"Speedup (sequential / concurrent): {speedup:.2f}x")