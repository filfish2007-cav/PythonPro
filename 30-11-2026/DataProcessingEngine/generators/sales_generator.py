import csv


def read_sales(filepath, batch_size=20):
    with open(filepath, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        batch = []
        for row in reader:
            batch.append(row)
            if len(batch) == batch_size:
                yield batch
                batch = []
        if batch:
            yield batch

