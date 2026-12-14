from multiprocessing import Pool
import random
import time

N = 10000000
WORKERS = 4


def sum_even_positive(chunk: list[int]) -> int:
    total = 0
    for x in chunk:
        if x > 0 and x % 2 == 0:
            total += x
    return total


def main() -> None:
    random.seed(42)
    data = [random.randint(-100, 1000) for _ in range(N)]

    # 1. Послідовний варіант
    t0 = time.perf_counter()
    seq_result = sum_even_positive(data)
    seq_time = time.perf_counter() - t0
    print(f"Послідовно: сума = {seq_result}, час = {seq_time:.4f} с")

    # 2. Багатопроцесорний варіант
    step = max(1, len(data) // WORKERS)
    chunks = [data[i: i + step] for i in range(0, len(data), step)]

    t1 = time.perf_counter()
    with Pool(processes=WORKERS) as pool:
        par_result = sum(pool.map(sum_even_positive, chunks))
    par_time = time.perf_counter() - t1
    print(f"Процеси ({WORKERS}): сума = {par_result}, час = {par_time:.4f} с")


if __name__ == "__main__":
    main()