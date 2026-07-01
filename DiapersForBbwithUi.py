# Name: Luz Ochoa
# Program: Diaper Cost Calculator (Canvas UI App)
# Purpose: Modern app-style GUI with rounded buttons
# ==========================================

import tkinter as tk
import datetime


# =========================
# CALCULATION FUNCTION
# =========================

def calculate():
    try:
        day = int(entry_day.get())
        night = int(entry_night.get())
        cost = float(entry_cost.get())
        days = int(entry_days.get())

        total_per_day = day + night
        total_diapers = total_per_day * days
        total_cost = total_diapers * cost

        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        result_label.config(
            text=(
            f"📅 Date: {timestamp}\n"
            f"🌞🌙 Diapers in 24h: {total_per_day}\n"
            f"📆 Days: {days}\n"
            f"🧷 Total Diapers: {total_diapers}\n"
            f"💰 Total Cost: ${total_cost:.2f}"
        )
        )

    except ValueError:
        result_label.config(text="❌ Please enter valid numbers.")


# =========================
# ROUNDED BUTTON (CANVAS)
# =========================

def rounded_button(parent, text, command, x, y, w, h, radius=20, color="#2b6cb0"):
    canvas = tk.Canvas(parent, width=w, height=h, bg=BG, highlightthickness=0)
    canvas.place(x=x, y=y)

    # Rounded rectangle
    canvas.create_arc((0, 0, radius*2, radius*2), start=90, extent=90, fill=color, outline=color)
    canvas.create_arc((w-radius*2, 0, w, radius*2), start=0, extent=90, fill=color, outline=color)
    canvas.create_arc((0, h-radius*2, radius*2, h), start=180, extent=90, fill=color, outline=color)
    canvas.create_arc((w-radius*2, h-radius*2, w, h), start=270, extent=90, fill=color, outline=color)

    canvas.create_rectangle(radius, 0, w-radius, h, fill=color, outline=color)
    canvas.create_rectangle(0, radius, w, h-radius, fill=color, outline=color)

    btn_text = canvas.create_text(w/2, h/2, text=text, fill="white", font=("Segoe UI", 12, "bold"))

    canvas.bind("<Button-1>", lambda e: command())


# =========================
# WINDOW SETUP
# =========================

window = tk.Tk()
window.title("Diaper Cost App")
window.geometry("520x700")
window.resizable(False, False)

BG = "#0b1220"
CARD = "#1e3a5f"
window.configure(bg=BG)


# =========================
# TITLE
# =========================

title = tk.Label(
    window,
    text="🍼😊Diaper Cost Calculator😊🍼",
    font=("Segoe UI", 18, "bold"),
    bg=BG,
    fg="white"
)
title.pack(pady=15)


# =========================
# INPUT CARD
# =========================

card = tk.Frame(window, bg=CARD, padx=15, pady=15)
card.place(x=25, y=70, width=470, height=320)


def label(text, y):
    tk.Label(card, text=text, bg=CARD, fg="white", font=("Segoe UI", 11)).place(x=10, y=y)


label("🌞 Number Diapers during Day", 10)
entry_day = tk.Entry(card, font=("Segoe UI", 12))
entry_day.place(x=10, y=35, width=440)

label("🌙 Number Diapers during Night", 70)
entry_night = tk.Entry(card, font=("Segoe UI", 12))
entry_night.place(x=10, y=95, width=440)

label("💰 Cost per Diaper ($)", 130)
entry_cost = tk.Entry(card, font=("Segoe UI", 12))
entry_cost.place(x=10, y=155, width=440)

label("📆 Number of Days to calculate", 190)
entry_days = tk.Entry(card, font=("Segoe UI", 12))
entry_days.place(x=10, y=215, width=440)


# =========================
# BUTTON (ROUNDED CANVAS)
# =========================

rounded_button(
    window,
    text="CALCULATE",
    command=calculate,
    x=170,
    y=420,
    w=180,
    h=50,
    color="#3b82f6"
)


# =========================
# RESULT AREA
# =========================

result_frame = tk.Frame(window, bg="#162a44", padx=15, pady=15)
result_frame.place(x=25, y=500, width=470, height=170)

result_label = tk.Label(
    result_frame,
    text="Results will appear here...",
    bg="#162a44",
    fg="white",
    font=("Segoe UI", 11),
    justify="center"
)
result_label.pack(anchor="w")


# =========================
# RUN APP
# =========================

window.mainloop()
