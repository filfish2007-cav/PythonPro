import asyncio
import ssl
import aiohttp
import certifi


async def fetch_content(session: aiohttp.ClientSession, url: str) -> int | str:
    try:
        async with session.get(url, timeout=aiohttp.ClientTimeout(total=10)) as resp:
            await resp.text()
            return resp.status
    except aiohttp.ClientError as exc:
        return f"Помилка запиту: {exc}"
    except asyncio.TimeoutError:
        return "Помилка: перевищено час очікування (timeout)"


async def fetch_all(urls: list[str]) -> None:
    ssl_context = ssl.create_default_context(cafile=certifi.where())
    connector = aiohttp.TCPConnector(ssl=ssl_context)

    async with aiohttp.ClientSession(connector=connector) as session:
        results = await asyncio.gather(*(fetch_content(session, url) for url in urls))

    for url, status in zip(urls, results):
        print(f"URL: {url}, Status: {status}")


if __name__ == "__main__":
    urls = [
        "https://httpbin.org/delay/3",
        "https://httpbin.org/delay/2",
        "https://httpbin.org/delay/4",
        "https://httpbin.org/wrong/",
        "https://httpbin.org/delay/1",
        "https://hard.rozetka.com.ua/ua/videocards/c80087/",
    ]
    asyncio.run(fetch_all(urls))