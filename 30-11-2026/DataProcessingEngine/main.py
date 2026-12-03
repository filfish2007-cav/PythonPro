from generators.sales_generator import read_sales
from models.sale import Sale
from services.analytics import SalesAnalytics


def main():
    analytics = SalesAnalytics()

    for batch in read_sales("data/sales.csv", batch_size=20):
        sales_batch = []
        for row in batch:
            try:
                sale = Sale(
                    id=row.get("id"),
                    product=row.get("product"),
                    category=row.get("category"),
                    quantity=row.get("quantity"),
                    price=row.get("price"),
                    status=row.get("status")
                )
                sales_batch.append(sale)
            except ValueError:
                continue

        for sale in sales_batch:
            analytics.add_sale(sale)

    analytics.save_report("reports/sales_report.txt")


if __name__ == "__main__":
    main()