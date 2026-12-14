import asyncio
import random
import time


async def download_page(url: str) -> str:
    delay = random.uniform(1, 5)
    await asyncio.sleep(delay)
    print(f"Завантажено {url} за {delay:.2f} с")
    return url


async def main(urls: list[str]) -> None:
    t0 = time.perf_counter()
    await asyncio.gather(*(download_page(url) for url in urls))
    print(f"Усі сторінки ({len(urls)}) завантажено за {time.perf_counter() - t0:.2f} с")


if __name__ == "__main__":
    urls = [
        "https://example.com/page-1",
        "https://example.com/page-2",
        "https://example.com/page-3",
        "https://example.com/page-4",
        "https://example.com/page-5",
        "https://example.com/page-6",
        "https://example.com/page-7",
    ]
    asyncio.run(main(urls))