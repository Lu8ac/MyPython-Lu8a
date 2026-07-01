# Name: Luz Ochoa
# Program: Formatting Fruit Yields
# Purpose: Demonstrates string formatting,
# alignment, spacing, and numeric formatting in Python

# =========================
# 1. INITIALIZATION
# =========================

num_kiwis = 2573
num_bananas = 3126
num_figs = 354


# =========================
# 2. FORMATTING DEMONSTRATIONS
# =========================
print("\nPurpose: Demonstrates string formatting,")
print("\nalignment, spacing, and numeric formatting in Python")
# --------------------------------------------------
# Default Alignment (no formatting applied)
# --------------------------------------------------

print("\nDEFAULT ALIGNMENT AND SPACING\n")
print(f"{'FRUIT'} {'COUNT'}")
print(f"{'Kiwis'} {num_kiwis}")
print(f"{'Bananas'} {num_bananas}")
print(f"{'Figs'} {num_figs}")


# --------------------------------------------------
# Right / Left Alignment Formatting
# --------------------------------------------------

print("\nFORMATTING TO THE INSIDE (RIGHT/LEFT ALIGNMENT)\n")
print(f"{'FRUIT':>10} {'COUNT':<10}")
print(f"{'Kiwis':>10} {num_kiwis:<10,}")
print(f"{'Bananas':>10} {num_bananas:<10,}")
print(f"{'Figs':>10} {num_figs:<10,}")


# --------------------------------------------------
# Center Alignment Formatting
# --------------------------------------------------

print("\nCENTER FORMATTING\n")
print(f"{'FRUIT':^10} {'COUNT':^10}")
print(f"{'Kiwis':^10} {num_kiwis:^10,}")
print(f"{'Bananas':^10} {num_bananas:^10,}")
print(f"{'Figs':^10} {num_figs:^10,}")


# --------------------------------------------------
# Outside Alignment Formatting
# --------------------------------------------------

print("\nFORMATTING TO THE OUTSIDE\n")
print(f"{'FRUIT':10} {'COUNT':>10}")
print(f"{'Kiwis':10} {num_kiwis:10,}")
print(f"{'Bananas':10} {num_bananas:10,}")
print(f"{'Figs':10} {num_figs:10,}")


# --------------------------------------------------
# Mixed Formatting (Customer Requirement Example)
# --------------------------------------------------

print("\nCUSTOMER REQUIREMENTS (MIXED FORMATTING)\n")
print(f"{'FRUIT':>10} {'COUNT':<10}")
print(f"{'Kiwis':<10} {num_kiwis:>10,}")
print(f"{'Bananas':<10} {num_bananas:>10,}")
print(f"{'Figs':<10} {num_figs:>10,}")
