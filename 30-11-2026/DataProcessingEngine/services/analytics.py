from pathlib import Path


class SalesAnalytics:
    def __init__(self):
        self.total_sales = 0
        self.completed_sales = 0
        self.total_revenue = 0.0
        self.product_quantities = {}
        self.product_revenues = {}
        self.category_revenues = {}

    def add_sale(self, sale):
        self.total_sales += 1
        self.product_quantities[sale.product] = self.product_quantities.get(sale.product, 0) + sale.quantity

        if sale.status == "completed":
            self.completed_sales += 1
            revenue = sale.quantity * sale.price
            self.total_revenue += revenue
            self.product_revenues[sale.product] = self.product_revenues.get(sale.product, 0.0) + revenue
            self.category_revenues[sale.category] = self.category_revenues.get(sale.category, 0.0) + revenue

    def get_average_check(self):
        if self.completed_sales == 0:
            return 0.0
        return self.total_revenue / self.completed_sales

    def get_most_popular_product(self):
        if not self.product_quantities:
            return "N/A"
        return max(self.product_quantities, key=self.product_quantities.get)

    def get_highest_revenue_category(self):
        if not self.category_revenues:
            return "N/A"
        return max(self.category_revenues, key=self.category_revenues.get)

    def get_top_5_products(self):
        sorted_products = sorted(
            self.product_revenues.items(),
            key=lambda item: item[1],
            reverse=True
        )
        return sorted_products[:5]

    def generate_report(self):
        lines = [
            "========== SALES ANALYTICS ==========",
            f"Total sales: {self.total_sales}",
            f"Total revenue: {self.total_revenue:.2f}",
            f"Average check: {self.get_average_check():.2f}",
            "",
            f"Most popular product: {self.get_most_popular_product()}",
            f"Highest revenue category: {self.get_highest_revenue_category()}",
            "",
            "Top 5 products:"
        ]

        for idx, (product, revenue) in enumerate(self.get_top_5_products(), start=1):
            lines.append(f"{idx}. {product} - {revenue:.2f}")

        lines.append("=====================================")
        return "\n".join(lines)

    def save_report(self, filepath):
        path = Path(filepath)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, mode="w", encoding="utf-8") as file:
            file.write(self.generate_report())