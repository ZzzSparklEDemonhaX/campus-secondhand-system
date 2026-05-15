import argparse
import statistics
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from urllib import request


def fetch(url, timeout):
    started = time.perf_counter()
    status = 0
    try:
        with request.urlopen(url, timeout=timeout) as response:
            status = response.status
    except Exception:
        status = 0
    elapsed_ms = (time.perf_counter() - started) * 1000
    return status, elapsed_ms


def percentile(values, ratio):
    if not values:
        return 0.0
    index = max(int(round((len(values) - 1) * ratio)), 0)
    return sorted(values)[index]


def main():
    parser = argparse.ArgumentParser(description="Simple concurrent HTTP load test.")
    parser.add_argument("--url", default="http://127.0.0.1:5000/", help="Target URL.")
    parser.add_argument("--requests", type=int, default=120, help="Total request count.")
    parser.add_argument("--concurrency", type=int, default=12, help="Concurrent workers.")
    parser.add_argument("--timeout", type=float, default=10.0, help="Per-request timeout in seconds.")
    args = parser.parse_args()

    results = []
    started = time.perf_counter()
    with ThreadPoolExecutor(max_workers=args.concurrency) as executor:
        futures = [executor.submit(fetch, args.url, args.timeout) for _ in range(args.requests)]
        for future in as_completed(futures):
            results.append(future.result())
    total_seconds = time.perf_counter() - started

    statuses = [status for status, _ in results]
    latencies = [elapsed for _, elapsed in results]
    success = sum(1 for status in statuses if 200 <= status < 400)
    failed = len(results) - success
    throughput = len(results) / total_seconds if total_seconds else 0.0

    print(f"url={args.url}")
    print(f"requests={len(results)}")
    print(f"concurrency={args.concurrency}")
    print(f"success={success}")
    print(f"failed={failed}")
    print(f"duration_seconds={total_seconds:.3f}")
    print(f"throughput_rps={throughput:.2f}")
    print(f"latency_avg_ms={statistics.mean(latencies):.2f}")
    print(f"latency_p95_ms={percentile(latencies, 0.95):.2f}")
    print(f"latency_max_ms={max(latencies):.2f}")


if __name__ == "__main__":
    main()

