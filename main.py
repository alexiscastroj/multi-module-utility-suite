import sys
sys.path.insert(0, 'faker_lib.zip')
import tkinter as tk
from tkinter import messagebox
import database
from faker import Faker
import random

fake = Faker()

database.init_db()

def clear_window():
    for widget in window.winfo_children():
        widget.destroy()

def generate_and_update(card_container):
    for widget in card_container.winfo_children():
        widget.destroy()

    name_str = fake.name()
    email_str = fake.email()
    phone_str = fake.phone_number()
    issue_year = random.randint(2022, 2026)
    expiry_year = issue_year + 5
    random_month = random.randint(1, 12)
    random_day = random.randint(1, 28)

    date_issued = f"{random_month:02d}/{random_day:02d}/{issue_year}"
    date_expires = f"{random_month:02d}/{random_day:02d}/{expiry_year}"

    card_header = tk.Label(card_container, text="IDENTIFICATION CARD", font=("Arial", 11, "bold"), bg="#2563EB", fg="white")
    card_header.pack(fill="x", ipady=8, pady=(0, 15))
    card_body = tk.Frame(card_container, bg="white")

    avatar_frame = tk.Frame(card_body, bg="#E5E7EB", width=86, height=92, bd=1, relief="solid")
    avatar_frame.pack(side="left", anchor="n", padx=(0, 15))
    avatar_frame.pack_propagate(False)

    avatar_color = random.choice(["#10B981", "#3B82F6", "#8B5CF6", "#EF4444", "#F59E0B"])
    for row_idx in range(4):
        for col_idx in range(4):
            is_colored = random.choice([True, False])
            pixel_bg = avatar_color if is_colored else "#F3F4F6"

            pixel = tk.Frame(avatar_frame, bg=pixel_bg, width=20, height=21)
            pixel.place(x=col_idx * 21 + 2, y=row_idx * 22 + 2)

    card_body.pack(fill="both", expand=True, padx=15, pady=10)
    
    text_frame = tk.Frame(card_body, bg="white")
    text_frame.pack(side="left", fill="both", expand=True)

    row1 = tk.Frame(text_frame, bg="white")
    row1.pack(fill="x", pady=2)
    tk.Label(row1, text="FULL NAME: ", font=("Arial", 8, "bold"), fg="#6B7280", bg="white").pack(side="left", anchor="w")
    tk.Label(row1, text=name_str, font=("Arial", 10, "bold"), fg="#1F2937", bg="white").pack(side="left", anchor="w", padx=5)

    row2 = tk.Frame(text_frame, bg="white")
    row2.pack(fill="x", pady=2)
    tk.Label(row2, text="EMAIL ADDR: ", font=("Arial", 8, "bold"), fg="#6B7280", bg="white").pack(side="left", anchor="w")
    tk.Label(row2, text=email_str, font=("Arial", 9), fg="#374151", bg="white").pack(side="left", anchor="w", padx=5)

    row3 = tk.Frame(text_frame, bg="white")
    row3.pack(fill="x", pady=2)
    tk.Label(row3, text="PHONE NO: ", font=("Arial", 8, "bold"), fg="#6B7280", bg="white").pack(side="left", anchor="w")
    tk.Label(row3, text=phone_str, font=("Arial", 9), fg="#374151", bg="white").pack(side="left", anchor="w", padx=5)

    row4 = tk.Frame(text_frame, bg="white")
    row4.pack(fill="x", pady=2)
    tk.Label(row4, text="ISSUED: ", font=("Arial", 8, "bold"), fg="#6B7280", bg="white").pack(side="left", anchor="w")
    tk.Label(row4, text=date_issued, font=("Arial", 9), fg="#374151", bg="white").pack(side="left", anchor="w", padx=(0, 15))

    tk.Label(row4, text="EXPIRES: ", font=("Arial", 8, "bold"), fg="#6B7280", bg="white").pack(side="left", anchor="w")
    tk.Label(row4, text=date_expires, font=("Arial", 9), fg="#EF4444", bg="white").pack(side="left", anchor="w")
                                                                                     
    serial_no = f"ID-{random.randint(100000, 999999)}-{random.choice(['A', 'B', 'C', 'X'])}"

    security_row = tk.Frame(text_frame, bg="white")
    security_row.pack(fill="x", pady=(15, 0))
    tk.Label(security_row, text="STATUS: ACTIVE", font=("Arial", 7, "bold"), fg="#059669", bg="#E6F4EA", padx=4, pady=2).pack(side="left")
    tk.Label(security_row, text=f"SERIAL NO: {serial_no}", font=("Courier", 8, "bold"), fg="#9CA3AF", bg="white").pack(side="right", anchor="e")

def show_dashboard():
    clear_window()

    dashboard_title = tk.Label(window, text="Fake Data Generator Dashboard", font=("Arial", 14, "bold"))
    dashboard_title.pack(pady=20)

    card_container = tk.Frame(window, bg="white", width=400, height=220, bd=2, relief="groove")
    card_container.pack(pady=10)
    card_container.pack_propagate(False)

    generate_btn = tk.Button(window, text="Generate Fresh Profile Info", font=("Arial", 11), command=lambda: generate_and_update(card_container))
    generate_btn.pack(pady=10)

def login_clicked():
    username_text = username_input.get()
    password_text = password_input.get()

    if username_text == "" or password_text == "":
        print("Validation Error: One or both fields are completely blank!")
    else: 
        if database.check_user_credentials(username_text, password_text):
            messagebox.showinfo("Success", "Login successful! Welcome back.")
            show_dashboard()
        else:
            messagebox.showerror("Error", "Invalid username or password.")
        
def register_clicked():
    username_text = username_input.get()
    password_text = password_input.get()
    
    if username_text == "" or password_text == "":
        print("Registration Error: Cannot create account with empty fields!")
    else: 
        database.create_account(username_text, password_text)
        print(f"Interface Log: Sent Registration request for '{username_text}'.")
        messagebox.showinfo("Success", "Account created successfully!")

window = tk.Tk()
window.title("Fake ID")
window.geometry("500x400")

title_heading = tk.Label(window, text="Account Authenticator", font=("Arial", 14, "bold"))
title_heading.pack(pady=20)

username_label = tk.Label(window, text="Username:", font=("Arial", 11))
username_label.pack(pady=(10, 2))

username_input = tk.Entry(window, font=("Arial", 11))
username_input.pack(pady=5)

username_label = tk.Label(window, text="Password:", font=("Arial", 11))
username_label.pack(pady=(10, 2))

password_input = tk.Entry(window, show="*", font=("Arial", 11))
password_input.pack(pady=5)

login_button = tk.Button(window, text="Login", font=("Arial", 11), command=login_clicked)
login_button.pack(pady=20)

register_button = tk.Button(window, text="Register", font=("Arial", 11), command=register_clicked)
register_button.pack(pady=10)

window.mainloop()