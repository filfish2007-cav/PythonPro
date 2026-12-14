from multiprocessing import Pool
import math
import threading
import sys
import time

N = 200_000
WORKERS = 4


def prod_range(bounds: tuple[int, int]) -> int:
    start, end = bounds
    result = 1
    for x in range(start, end):
        result *= x
    return result


def make_ranges(n: int, workers: int) -> list[tuple[int, int]]:
    step = max(1, (n - 1) // workers)
    ranges: list[tuple[int, int]] = []
    for start in range(1, n + 1, step):
        end = min(n + 1, start + step)
        ranges.append((start, end))
    return ranges


def run_sequential(ranges: list[tuple[int, int]]) -> tuple[int, float]:
    t0 = time.perf_counter()
    total = 1
    for r in ranges:
        total *= prod_range(r)
    return total, time.perf_counter() - t0


def run_threaded(ranges: list[tuple[int, int]]) -> tuple[int, float]:
    parts: list[int] = [1] * len(ranges)
    threads: list[threading.Thread] = []

    def worker(idx: int, bounds: tuple[int, int]) -> None:
        parts[idx] = prod_range(bounds)

    t0 = time.perf_counter()

    for idx, r in enumerate(ranges):
        t = threading.Thread(target=worker, args=(idx, r))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    total = 1
    for p in parts:
        total *= p
    return total, time.perf_counter() - t0


def run_multiprocess(ranges: list[tuple[int, int]]) -> tuple[int, float]:
    t0 = time.perf_counter()
    with Pool(processes=WORKERS) as pool:
        parts = pool.map(prod_range, ranges)
    total = 1
    for p in parts:
        total *= p
    return total, time.perf_counter() - t0


def main() -> None:
    sys.set_int_max_str_digits(0)

    ranges = make_ranges(N, WORKERS)

    seq_res, seq_time = run_sequential(ranges)
    print(f"Последовательно: цифр={len(str(seq_res))}, время={seq_time:.4f} с")

    thr_res, thr_time = run_threaded(ranges)
    print(f"Потоки ({WORKERS}): цифр={len(str(thr_res))}, время={thr_time:.4f} с")

    mp_res, mp_time = run_multiprocess(ranges)
    print(f"Процессы ({WORKERS}): цифр={len(str(mp_res))}, время={mp_time:.4f} с")

    ## Проверка корректности
    assert seq_res == thr_res == mp_res
    assert seq_res == math.factorial(N)


if __name__ == "__main__":
    main()