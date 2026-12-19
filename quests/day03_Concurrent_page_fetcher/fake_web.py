import asyncio

running = 0
max_running = 0


def reset() -> None:
    global running, max_running
    running = max_running = 0


async def fetch(url: str) -> str:
    global running, max_running
    running += 1
    max_running = max(max_running, running)
    try:
        await asyncio.sleep(5 if "slow" in url else 0.2)
        return f"<html><body>{url}</body></html>"
    finally:
        running -= 1