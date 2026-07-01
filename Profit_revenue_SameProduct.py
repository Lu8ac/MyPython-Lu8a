# Name: Luz Ochoa
# Program: Profit and Revenue Report System (CSV Export Version)
print("\n Purpose: Calculates sales data, previews report, and exports to CSV\n")
# ==========================================

import csv
import datetime


# =========================
# 1. INITIALIZATION
# =========================

num_products_sold = 0
product_price = 0.0
product_cost = 0.0
revenue = 0.0
profit = 0.0
profit_rate = 0.0


# =========================
# 2. INPUT
# =========================

print("\n--- Profit & Revenue System ---\n")

num_products_sold = int(input("Enter number of products sold: "))
product_price = float(input("Enter product retail price: $"))
product_cost = float(input("Enter product cost to company: $"))


# =========================
# 3. PROCESS
# =========================

revenue = num_products_sold * product_price
profit = (product_price - product_cost) * num_products_sold
profit_rate = (product_price - product_cost) / product_price

timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# =========================
# 4. PREVIEW REPORT (WHAT WILL GO INTO CSV)
# =========================

print("\n========================================")
print("        REPORT PREVIEW (CSV DATA)")
print("========================================")

print(f"Date:            {timestamp}")
print(f"Number Sold:     {num_products_sold}")
print(f"Product Price:   ${product_price:.2f}")
print(f"Product Cost:    ${product_cost:.2f}")
print(f"Revenue:         ${revenue:.2f}")
print(f"Profit:          ${profit:.2f}")
print(f"Profit Rate:     {profit_rate:.1%}")

print("========================================\n")


# =========================
# 5. ASK USER BEFORE EXPORT
# =========================

save_csv = input("Do you want to save this report to CSV? (yes/no): ").strip().lower()


if save_csv in ["yes", "y"]:

    filename = "profit_report.csv"

    with open(filename, mode="w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["Field", "Value"])
        writer.writerow(["Date", timestamp])
        writer.writerow(["Number Sold", num_products_sold])
        writer.writerow(["Product Price", product_price])
        writer.writerow(["Product Cost", product_cost])
        writer.writerow(["Revenue", revenue])
        writer.writerow(["Profit", profit])
        writer.writerow(["Profit Rate", profit_rate])

    print(f"\nCSV file '{filename}' created successfully!")

else:
    print("\nCSV export cancelled. No file was created.")


# =========================
# 6. DATA TEST (DEBUG SECTION)
# =========================

print("\nDATA TEST SECTION")
print("----------------------------------------")
print(f"num_products_sold = {num_products_sold}")
print(f"product_price     = {product_price}")
print(f"product_cost      = {product_cost}")
print(f"revenue           = {revenue}")
print(f"profit            = {profit}")
print(f"profit_rate       = {profit_rate}")
print("----------------------------------------")
