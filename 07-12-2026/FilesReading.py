from pathlib import Path
import threading
import time

FILES = [
    Path("large_file_1.txt"),
    Path("large_file_2.txt"),
    Path("large_file_3.txt"),
    Path("large_file_4.txt"),
]
TARGET = "NEEDLE_TEXT"
LINES_PER_FILE = 11_000_000


def create_sample_files() -> None:
    line = "some log entry with numbers 1234567890 and filler text here\n"
    for i, path in enumerate(FILES):
        if path.exists():
            continue
        with open(path, "w", encoding="utf-8") as f:
            for j in range(LINES_PER_FILE):
                if j == LINES_PER_FILE - 10 - i:
                    f.write(f"prefix {TARGET} suffix in line {j}\n")
                else:
                    f.write(line)


def count_in_file(path: Path, target: str) -> int:
    count = 0
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            if target in line:
                count += 1
    return count


def run_sequential() -> tuple[dict[str, int], float]:
    counts: dict[str, int] = {}
    t0 = time.perf_counter()

    for path in FILES:
        counts[path.name] = count_in_file(path, TARGET)

    return counts, time.perf_counter() - t0


def run_threaded() -> tuple[dict[str, int], float]:
    counts: dict[str, int] = {}
    lock = threading.Lock()
    threads: list[threading.Thread] = []

    def worker(file_path: Path) -> None:
        found = count_in_file(file_path, TARGET)
        with lock:
            counts[file_path.name] = found

    t0 = time.perf_counter()

    for path in FILES:
        t = threading.Thread(target=worker, args=(path,))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    return counts, time.perf_counter() - t0


def main() -> None:
    create_sample_files()

    seq_counts, seq_time = run_sequential()
    print(f"Последовательно: найдено={seq_counts}, время={seq_time:.4f} с")

    thr_counts, thr_time = run_threaded()
    print(f"Потоки ({len(FILES)}): найдено={thr_counts}, время={thr_time:.4f} с")


if __name__ == "__main__":
    main()