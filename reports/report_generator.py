from collections import defaultdict
import matplotlib.pyplot as plt  # 👈 added for visualizations

class ReportGenerator:
    def __init__(self, account):
        self.account = account

    def monthly_report(self, year: int, month: int):
        txs = self.account.get_transactions()
        by_category = defaultdict(float)
        income = 0.0
        expense = 0.0
        for t in txs:
            if t.date.year == year and t.date.month == month:
                if t.__class__.__name__ == 'Income':
                    income += t.amount
                else:
                    expense += t.amount
                by_category[t.category] += t.amount
        return {
            "year": year,
            "month": month,
            "income": income,
            "expense": expense,
            "net": income - expense,
            "by_category": dict(by_category),
            "balance": self.account.get_balance(),
        }

    def pretty_print(self, report: dict):
        lines = []
        lines.append(f"Monthly Report: {report['year']}-{report['month']:02d}")
        lines.append(f"Income: {report['income']:.2f}")
        lines.append(f"Expense: {report['expense']:.2f}")
        lines.append(f"Net: {report['net']:.2f}")
        lines.append(f"Balance: {report['balance']:.2f}")
        lines.append("By category:")
        for c, amt in report['by_category'].items():
            lines.append(f"  - {c}: {amt:.2f}")
        return "\n".join(lines)


# -----------------------------------------------------------
# 👇 Added visualization helper class
# -----------------------------------------------------------
class Visualizer:
    def __init__(self, report):
        self.report = report

    def show_bar_chart(self):
        """Show bar chart comparing Income vs Expense."""
        income = self.report['income']
        expense = self.report['expense']

        plt.figure(figsize=(5, 4))
        plt.bar(['Income', 'Expense'], [income, expense])
        plt.title(f"Income vs Expense - {self.report['year']}-{self.report['month']:02d}")
        plt.xlabel('Type')
        plt.ylabel('Amount')
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.tight_layout()
        plt.show()

    def show_pie_chart(self):
        """Show pie chart for category-wise breakdown."""
        labels = list(self.report['by_category'].keys())
        values = list(self.report['by_category'].values())

        if not labels or not values:
            print("No data available for pie chart.")
            return

        plt.figure(figsize=(5, 5))
        plt.pie(values, labels=labels, autopct='%1.1f%%', startangle=140)
        plt.title(f"Spending by Category - {self.report['year']}-{self.report['month']:02d}")
        plt.tight_layout()
        plt.show()
