# Name: Luz Ochoa
# Program: Movie Ticket Purchase System with arrays
#
# PURPOSE:
# Simulates a real ticket ordering system where users:
# • Select ticket categories
# • Enter quantities
# • Purchase multiple ticket types
# • View order summary
# • Calculate final total automatically
#
# CONCEPTS PRACTICED:
# • Lists
# • Constants
# • Functions
# • Loops (while / for)
# • Input validation
# • Accumulators
# • Indexing
# ==========================================================


# ==========================================================
# SECTION 1 — STORE SYSTEM DATA
# ==========================================================
#
# Lists store related information.
#
# Position 0 → Child
# Position 1 → Student
# Position 2 → Adult
# Position 3 → Senior
#
# All lists must stay aligned.
#
# Example:
# ticket_prices[0]
# means price of child ticket
# ==========================================================

ticket_ages = [6, 18, 60, 120]

ticket_prices = [8.00, 10.00, 10.00, 12.00]

ticket_types = [
    "Child",
    "Student",
    "Adult",
    "Senior"
]


# ==========================================================
# SECTION 2 — INDEX CONSTANTS
# ==========================================================
#
# Instead of remembering:
#     index 0 = child
#
# Create readable names.
#
# This makes code easier to maintain.
# ==========================================================

CHILD = 0
STUDENT = 1
ADULT = 2
SENIOR = 3


# ==========================================================
# SECTION 3 — MAIN PROGRAM
# ==========================================================
#
# Controls entire purchase flow.
#
# Responsibilities:
# 1. Show menu
# 2. Validate selection
# 3. Call ordering function
# 4. Store quantities
# 5. Print final order
# ==========================================================

def main():

    keep_ordering = True

    # Stores quantity purchased
    tickets_purchased = [0, 0, 0, 0]

    while keep_ordering:

        print("\n===================================")
        print("       MOVIE TICKET SYSTEM with arrays")
        print("===================================")

        print("1 → Child")
        print("2 → Student")
        print("3 → Adult")
        print("4 → Senior")
        print("0 → Checkout")

        try:
            ticket_choice = int(
                input("\nSelect ticket type: ")
            )

        except ValueError:
            print("Please enter numbers only.")
            continue


# ----------------------------------------------------------
# Exit ordering
# ----------------------------------------------------------

        if ticket_choice == 0:
            keep_ordering = False
            break


# ----------------------------------------------------------
# Invalid choice protection
# ----------------------------------------------------------

        if ticket_choice < 1 or ticket_choice > 4:
            print("Choose options 1–4 only.")
            continue


# ----------------------------------------------------------
# Purchase tickets
# ----------------------------------------------------------

        tickets_purchased[ticket_choice - 1] += take_ticket_order(
            ticket_choice - 1
        )


# ----------------------------------------------------------
# Print receipt
# ----------------------------------------------------------

    print_ticket_order(
        tickets_purchased
    )


# ==========================================================
# SECTION 4 — ORDER FUNCTION
# ==========================================================
#
# Receives ticket type.
#
# Determines:
# • Price
# • Description
# • Quantity
#
# Returns:
# Number purchased
# ==========================================================

def take_ticket_order(ticket_index):

    ticket_price = ticket_prices[ticket_index]

    ticket_name = ticket_types[ticket_index]

    quantity = int(

        input(
            f"Enter quantity of "
            f"${ticket_price:.2f} "
            f"{ticket_name} tickets: "
        )

    )

    return quantity


# ==========================================================
# SECTION 5 — PRINT RECEIPT
# ==========================================================
#
# Reads purchase list.
#
# Calculates:
# Quantity × Price
#
# Uses accumulator pattern:
#
# total += value
#
# ==========================================================

def print_ticket_order(
        tickets_purchased
):

    total = 0.0

    print("\n")
    print("===================================")
    print("          PURCHASE SUMMARY")
    print("===================================")

    for index in range(4):

        if tickets_purchased[index] > 0:

            subtotal = (
                tickets_purchased[index]
                *
                ticket_prices[index]
            )

            total += subtotal

            print(
                f"{tickets_purchased[index]} "
                f"{ticket_types[index]} tickets"
            )

            print(
                f"Price: "
                f"${ticket_prices[index]:.2f}"
            )

            print(
                f"Subtotal: "
                f"${subtotal:.2f}\n"
            )

    print("-----------------------------------")

    print(
        f"TOTAL DUE: "
        f"${total:.2f}"
    )

    print("\nThank you for your purchase!")


# ==========================================================
# PROGRAM START
# ==========================================================

main()
