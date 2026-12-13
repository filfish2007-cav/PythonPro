import ssl
import time
import urllib.request
import certifi
import threading
from datetime import datetime
import multiprocessing

URLS = [
    "https://example.com",
    "https://www.iana.org/help/example-domains",
    "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf",
    "https://raw.githubusercontent.com/octocat/Spoon-Knife/master/README.md",
]

SSL_CONTEXT = ssl.create_default_context(cafile=certifi.where())


def fetch_url(url: str) -> int:
    with urllib.request.urlopen(url, timeout=10, context=SSL_CONTEXT) as response:
        data = response.read()
        return len(data)

def now_str() -> str:
    return datetime.now().strftime("%H:%M:%S.%f")[:-3]


# ---- Послідовний завантажувач файлів ----


def run_sequential(urls: list[str]) -> list[int]:
    results = []
    for url in urls:
        size = fetch_url(url)
        results.append(size)
        print(f"[SEQ] {url} -> {size} байт")
    return results


# ---- Багатопоточний завантажувач файлів -----


def worker(url: str, index: int, results: list[int]) -> None:
    thread_name = threading.current_thread().name
    t_start = time.perf_counter()
    print(f"[{now_str()}] [{thread_name}] СТАРТ: {url}")

    size = fetch_url(url)
    results[index] = size

    total_time = time.perf_counter() - t_start
    print(f"[{now_str()}] [{thread_name}] КОНЕЦ: {url} -> {size} байт (за {total_time:.2f} с)")


def run_threaded(urls: list[str]) -> list[int]:
    results = [0] * len(urls)
    threads = []

    for i, url in enumerate(urls):
        t = threading.Thread(target=worker, args=(url, i, results))
        threads.append(t)
        t.start()  # запускаем поток

    for t in threads:
        t.join()  # ждём завершения каждого потока

    return results


# ---- Багатопроцесорний завантажувач файлів ----

def worker2(url: str, index: int, results) -> None:
    size = fetch_url(url)
    results[index] = size
    print(f"[PROC {multiprocessing.current_process().name}] {url} -> {size} байт")


def run_multiprocess(urls: list[str]) -> list[int]:
    with multiprocessing.Manager() as manager:
        results = manager.list([0] * len(urls))
        processes = []

        for i, url in enumerate(urls):
            p = multiprocessing.Process(target=worker2, args=(url, i, results))
            processes.append(p)
            p.start()

        for p in processes:
            p.join()

        return list(results)


if __name__ == "__main__":
    start = time.perf_counter()
    run_sequential(URLS)
    elapsed = time.perf_counter() - start
    print(f"Последовательно: {elapsed:.2f} с")

    start = time.perf_counter()
    run_threaded(URLS)
    elapsed = time.perf_counter() - start
    print(f"Многопоточно (threading): {elapsed:.2f} с")

    start = time.perf_counter()
    run_multiprocess(URLS)
    elapsed = time.perf_counter() - start
    print(f"Многопроцессорно (multiprocessing): {elapsed:.2f} с")



