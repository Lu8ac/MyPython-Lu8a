#CINEMA TICKET SYSTEM
#Lu 8a

import datetime
import random

TAX_RATE = 0.08

#Seat zones with price variation (real cinema logic)
SEAT_ZONES = {
    "front": 8.00,
    "middle": 12.00,
    "vip": 18.00
}

print("\nThis program calculates total to pay at the cinema")

print("\n=======================================")
print("      CINEMA TICKET SYSTEM v3.0")
print("   Smart Seating + Dynamic Pricing")
print("=======================================\n")

while True:

    now = datetime.datetime.now()

    #INPUT
    movie_name = input("Enter movie name: ")
    num_tickets = int(input("Enter number of tickets: "))

    print("\nSeat zones available:")
    print("1 - Front ($8)")
    print("2 - Middle ($12)")
    print("3 - VIP ($18)")

    zone_choice = input("Choose seat zone (1/2/3): ")

    if zone_choice == "1":
        zone = "front"
    elif zone_choice == "2":
        zone = "middle"
    else:
        zone = "vip"

    discount_code = input("Enter discount code (or press Enter): ")

    #PROCESS - seat generation (random like real cinema)
    seats = []
    row = random.randint(1, 20)

    for i in range(num_tickets):
        seat_number = f"R{row}-S{random.randint(1, 30)}"
        seats.append(seat_number)

    ticket_price = SEAT_ZONES[zone]
    subtotal = num_tickets * ticket_price

    #Discount logic
    if discount_code == "SAVE10":
        discount = subtotal * 0.10
    elif discount_code == "SAVE20":
        discount = subtotal * 0.20
    else:
        discount = 0

    taxable = subtotal - discount
    tax = taxable * TAX_RATE
    total = taxable + tax

    #OUTPUT RECEIPT
    receipt = f"""
=======================================
           MOVIE RECEIPT
=======================================
Date: {now.strftime('%Y-%m-%d %H:%M:%S')}
Movie: {movie_name}
Zone: {zone.upper()}
Seats: {', '.join(seats)}

Ticket Price: ${ticket_price:.2f}
Subtotal: ${subtotal:.2f}
Discount: -${discount:.2f}
Tax: ${tax:.2f}
---------------------------------------
TOTAL: ${total:.2f}
=======================================
"""

    print(receipt)

    print("Delivery Options:")
    print("1 - Print receipt")
    print("2 - SMS (simulated)")
    print("3 - Bluetooth (simulated)")

    choice = input("Choose option: ")

    if choice == "1":
        print("Receipt printed successfully.")

    elif choice == "2":
        print("Sending SMS... (simulation)")
        print("Real systems use APIs like Twilio.")

    elif choice == "3":
        print("Sending via Bluetooth... (simulation)")
        print("Requires device pairing + external libraries.")

    # Accept high low caps (YES/NO INPUT)
    again = input("\nRun again program? (yes/no): ").strip().lower()

    if again not in ["yes", "y"]:
        break

print("\nSystem closed. Thank you for using Cinema System!")
