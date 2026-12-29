"""Load test for the mood API.

Start the API first, in another terminal:  uvicorn main:app   (no --reload)
Then run:                                  python load_test.py

It needs no extra packages.
"""

import argparse
import json
import statistics
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

# A mix of short and longer texts, because longer texts take the model more time.
TEXTS = [
    "I love this",
    "ugh",
    "Oh great, another Monday",
    "I am so excited for the weekend",
    "I got the job but I will miss my team",
    "The meeting moved to three, then to four, and now nobody knows if it is "
    "happening at all, so I made tea and sat by the window until it got dark",
]


def send_one(url, text):
    """Send one request. Return (client ms, server ms), or the error."""
    body = json.dumps({"text": text}).encode()
    request = urllib.request.Request(
        url, data=body, headers={"Content-Type": "application/json"}
    )
    # Start the clock before sending, so we count everything the caller waits for.
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            reply = json.load(response)
    except Exception as error:
        return error
    client_ms = (time.perf_counter() - start) * 1000
    return client_ms, reply["latency_ms"]


def percentile(values, percent):
    """The value that `percent` of the requests were at or below."""
    ordered = sorted(values)
    position = round(percent / 100 * (len(ordered) - 1))
    return ordered[position]


def run_level(url, at_once, total):
    """Send `total` requests, keeping `at_once` of them in flight."""
    texts = [TEXTS[i % len(TEXTS)] for i in range(total)]
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=at_once) as pool:
        results = list(pool.map(lambda text: send_one(url, text), texts))
    seconds = time.perf_counter() - start

    errors = [r for r in results if isinstance(r, Exception)]
    good = [r for r in results if not isinstance(r, Exception)]
    if not good:
        raise SystemExit(f"Every request failed. Is the API running? {errors[0]}")

    client = [r[0] for r in good]
    server = [r[1] for r in good]
    print(
        f"| {at_once} | {statistics.median(client):.0f} | {percentile(client, 95):.0f} "
        f"| {statistics.median(server):.0f} | {len(good) / seconds:.1f} | {len(errors)} |",
        flush=True,
    )
    if errors:
        print(f"  First error: {errors[0]}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default="http://127.0.0.1:8000/mood")
    parser.add_argument("--levels", type=int, nargs="+", default=[1, 5, 20, 80])
    parser.add_argument("--requests", type=int, default=200, help="requests per level")
    args = parser.parse_args()

    # The first few calls are slower while things warm up. Do not count them.
    for text in TEXTS:
        result = send_one(args.url, text)
        if isinstance(result, Exception):
            raise SystemExit(f"Could not reach the API at {args.url}: {result}")

    print("| At once | p50 ms | p95 ms | Server p50 ms | Requests per second | Errors |")
    print("|---------|--------|--------|---------------|---------------------|--------|")
    for at_once in args.levels:
        run_level(args.url, at_once, args.requests)


if __name__ == "__main__":
    main()
