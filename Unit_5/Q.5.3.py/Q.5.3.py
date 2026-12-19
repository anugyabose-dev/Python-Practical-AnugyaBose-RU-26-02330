# Name: Anugya Bose
# ERP: RU-26-02330
# Unit: 5
# Question: 5.3

import numpy as np
import matplotlib.pyplot as plt

# ---------- data (amounts in thousands of Rs) ----------
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
revenue = [120, 135, 150, 145, 170, 185, 175, 190, 210, 225, 250, 280]
expenses = [90, 95, 105, 110, 120, 130, 128, 135, 145, 150, 165, 180]
ad_spend = [10, 12, 14, 13, 18, 20, 19, 22, 25, 27, 32, 38]

# profit = revenue - expenses
profit = []
for i in range(12):
    profit.append(revenue[i] - expenses[i])

categories = ["Electronics", "Furniture", "Clothing", "Grocery", "Books"]
category_sales = [450, 320, 380, 520, 150]

np.random.seed(5)
order_values = np.random.normal(1500, 400, 200)     # 200 random order values

# ---------- create the 2 x 2 figure ----------
fig, axes = plt.subplots(2, 2, figsize=(13, 9))
fig.suptitle("Executive Business Analytics Dashboard", fontsize=18, fontweight="bold")

# (1) line plot - revenue vs expenses
ax1 = axes[0, 0]
ax1.plot(months, revenue, color="green", marker="o", linewidth=2, label="Revenue")
ax1.plot(months, expenses, color="red", marker="s", linewidth=2, linestyle="--", label="Expenses")
ax1.set_title("Monthly Revenue vs Expenses")
ax1.set_xlabel("Month")
ax1.set_ylabel("Amount (Rs thousands)")
ax1.legend()
ax1.grid(True, linestyle=":", alpha=0.7)

# (2) scatter plot - ad spend vs profit
ax2 = axes[0, 1]
ax2.scatter(ad_spend, profit, color="purple", s=80, edgecolors="black", label="Months")
ax2.set_title("Ad Spend vs Profit")
ax2.set_xlabel("Ad Spend (Rs thousands)")
ax2.set_ylabel("Profit (Rs thousands)")
ax2.legend()
ax2.grid(True, linestyle=":", alpha=0.7)

# (3) bar chart - category wise sales
ax3 = axes[1, 0]
colors = ["#3498db", "#e67e22", "#2ecc71", "#e74c3c", "#9b59b6"]
bars = ax3.bar(categories, category_sales, color=colors, label="Sales")
ax3.set_title("Category-wise Sales")
ax3.set_xlabel("Category")
ax3.set_ylabel("Sales (Rs thousands)")
for bar in bars:
    h = bar.get_height()
    ax3.text(bar.get_x() + bar.get_width() / 2, h + 5, str(h), ha="center")
ax3.legend()
ax3.grid(True, axis="y", linestyle=":", alpha=0.7)

# (4) histogram - order value distribution
ax4 = axes[1, 1]
ax4.hist(order_values, bins=12, color="orange", edgecolor="black", label="Orders")
ax4.set_title("Order Value Distribution")
ax4.set_xlabel("Order Value (Rs)")
ax4.set_ylabel("Number of Orders")
ax4.legend()
ax4.grid(True, linestyle=":", alpha=0.7)

fig.tight_layout(rect=[0, 0, 1, 0.95])      # leave space for the suptitle
fig.savefig("dashboard.png", dpi=200)
print("dashboard.png saved")
plt.show()