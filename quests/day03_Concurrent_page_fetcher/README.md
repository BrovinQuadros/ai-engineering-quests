# Concurrent Page Fetcher (`asyncio`)

A Python mini-project demonstrating asynchronous programming with `asyncio`—fetching multiple pages concurrently, capping simultaneous requests with a `Semaphore`, and handling timeouts cleanly without blocking the rest of the batch.

## Problem

A data team checks 20 partner pages every morning. Fetching them one by one takes ~4 seconds (0.2s per page), and a single hanging site can stall the entire job. This fetcher runs requests concurrently, limits in-flight connections so partner servers aren't overwhelmed, and times out slow pages gracefully.

## Project Structure

```text
day03_Concurrent_page_fetcher/
├── __init__.py
├── README.md
├── fake_web.py          # Simulated network (0.2s delay; 5s for "slow" URLs)
├── speed_run.py         # Async fetcher implementations
└── test_speed_run.py    # Unit, timing, and concurrency tests