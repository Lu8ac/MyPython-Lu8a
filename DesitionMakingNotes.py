#Name: Luz Ochoa
#Program: IF Statement Practice Lab (Combined Version)
#Purpose: Demonstrates decision-making in Python
# =====================================================

import datetime

print("\n=======================================")
print("   PYTHON IF STATEMENT PRACTICE LAB")
print("=======================================\n")

# Show date/time
print("Session Date:", datetime.datetime.now())
print("\n")


# =====================================================
# SECTION 1: BASIC IF / ELSE (MODULUS LOGIC)
# =====================================================

print("SECTION 1: Modulus Decision")

x = 6
y = 10
z = 4

print(f"Data Test -> x={x}, y={y}, z={z}")

if y >= z:
    y = y % z
else:
    y = y * x

print("Result y =", y)
print("\n")


# =====================================================
# SECTION 2: COMPARISON LOGIC
# =====================================================

print("SECTION 2: Comparison Logic")

x = 6
y = 8

print(f"Data Test -> x={x}, y={y}")

if y > x:
    y = y - x
else:
    y = y + x

print("Result y =", y)
print("\n")


# =====================================================
# SECTION 3: NOT EQUAL LOGIC
# =====================================================

print("SECTION 3: Not Equal Condition")

x = 4
y = 4

print(f"Data Test -> x={x}, y={y}")

if y != x:
    x = 5

print("Result x =", x)
print("\n")


# =====================================================
# SECTION 4: IF / ELIF DECISION TREE
# =====================================================

print("SECTION 4: Decision Tree")

x = 5
y = 7

print(f"Data Test -> x={x}, y={y}")

if x < y:
    print("x is less than y")
    x = y

elif x == y:
    print("x is equal to y")
    x = x + y

else:
    print("x is greater than y")
    x = x - y

print("Result x =", x)
print("\n")


# =====================================================
# SECTION 5: TICKET PRICE LOGIC
# =====================================================

print("SECTION 5: Ticket Pricing")

a = 5
c = 10.00
d = 8.00

print(f"Data Test -> a={a}, c={c}, d={d}")

if a < 5:
    ticket_cost = d
else:
    ticket_cost = c

print(f"Ticket Cost = ${ticket_cost:.2f}")
print("\n")


# =====================================================
# SECTION 6: SPEEDING TICKET SYSTEM
# =====================================================

print("SECTION 6: Speeding Ticket System")

speed_limit = int(input("Enter speed limit: "))
current_speed = int(input("Enter current speed: "))

speed_over = current_speed - speed_limit

if speed_over > 30:
    ticket = 255.0
elif speed_over > 20:
    ticket = 150.0
elif speed_over > 10:
    ticket = 100.0
elif speed_over > 5:
    ticket = 50.0
else:
    ticket = 0.0

print(f"You were {speed_over} mph over the limit")
print(f"Ticket cost: ${ticket:.2f}")
print("\n")


# =====================================================
# SECTION 7: MONEY DISTRIBUTION (REAL LIFE LOGIC)
# =====================================================

print("SECTION 7: Gift Distribution System")

num_grandchildren = int(input("Enter number of grandchildren: "))
saving_amt = float(input("Enter savings amount: "))
gift_per_child = float(input("Enter gift per child: "))

total_needed = num_grandchildren * gift_per_child

if total_needed > saving_amt:
    print("\nInsufficient funds!")
    print("Adjusting gift amount automatically...")

    gift_per_child = int(saving_amt / num_grandchildren)
    total_needed = num_grandchildren * gift_per_child

print("\nFinal Result:")
print(f"Grandchildren: {num_grandchildren}")
print(f"Gift per child: ${gift_per_child:.2f}")
print(f"Total needed: ${total_needed:.2f}")


# =====================================================
# END OF PROGRAM
# =====================================================

print("\n=======================================")
print("   END OF IF STATEMENT PRACTICE LAB")
print("=======================================\n")
