# Name: Luz Ochoa
# Program: Girl Scout Cookies Sales Tracker

# =========================
# 1. INITIALIZATION
# =========================

BOX_PRICE = 4.50  # constant price per box

starting_boxes = 0
ending_boxes = 0
boxes_sold = 0
money_made = 0.0


# =========================
# 2. INPUT
# =========================

print("\n--- Girl Scout Cookie Tracker ---\n")
print("\nThis program calculates your sales based on number of boxes\n")

starting_boxes = int(input("Enter starting number of cookie boxes: "))
ending_boxes = int(input("Enter ending number of cookie boxes: "))


# =========================
# 3. PROCESS
# =========================

boxes_sold = starting_boxes - ending_boxes
money_made = boxes_sold * BOX_PRICE


# =========================
# 4. OUTPUT
# =========================

print("\n=================================")
print("   GIRL SCOUT COOKIE REPORT")
print("=================================")

print(f"Starting Boxes:   {starting_boxes}")
print(f"Ending Boxes:     {ending_boxes}")
print(f"Boxes Sold:       {boxes_sold}")
print(f"Price per Box:    ${BOX_PRICE:.2f}")
print(f"Total Earnings:   ${money_made:.2f}")

print("=================================\n")


# =========================
# 5. DEBUG / TEST DATA
# =========================

print("DEBUG INFORMATION")
print("---------------------------------")
print(f"BOX_PRICE:        {BOX_PRICE}")
print(f"starting_boxes:   {starting_boxes}")
print(f"ending_boxes:     {ending_boxes}")
print(f"boxes_sold:       {boxes_sold}")
print(f"money_made:       {money_made}")
print("---------------------------------")
