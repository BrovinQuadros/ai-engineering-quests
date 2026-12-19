import asyncio

from . import fake_web


async def fetch_one(url: str) -> tuple[str, int]:
    html = await fake_web.fetch(url)
    return (url, len(html))


async def fetch_all(urls: list[str]) -> list[tuple[str, int]]:
    return list(await asyncio.gather(*(fetch_one(url) for url in urls)))


async def fetch_all_limited(urls: list[str], limit: int = 3) -> list[tuple[str, int]]:
    sem = asyncio.Semaphore(limit)

    async def bounded_fetch(url: str) -> tuple[str, int]:
        async with sem:
            return await fetch_one(url)

    return list(await asyncio.gather(*(bounded_fetch(url) for url in urls)))


async def fetch_all_safe(urls: list[str], timeout: float = 0.5) -> list[tuple[str, int | None]]:
    async def safe_fetch(url: str) -> tuple[str, int | None]:
        try:
            return await asyncio.wait_for(fetch_one(url), timeout=timeout)
        except TimeoutError:
            return (url, None)

    return list(await asyncio.gather(*(safe_fetch(url) for url in urls)))