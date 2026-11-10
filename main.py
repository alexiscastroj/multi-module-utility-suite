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

def generate_and_update(card_container, field_choices, session_counter, count_label):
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

    address_str = fake.city()
    job_str = fake.job()
    company_str = fake.company()

    dob_year = random.randint(1970, 2010)
    dob_month = random.randint(1, 12)
    dob_day = random.randint(1, 28)
    dob_str = f"{dob_month:02d}/{dob_day:02d}/{dob_year}/"

    blood_str = random.choice(["A+", "A-", "B+", "B-", "AB+", "O+", "O-"])
    nation_str = random.choice(["USA", "CAN", "GBR", "AUS", "DEU", "FRA", "JPN"])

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

    if field_choices["Name"].get():
        row_name = tk.Frame(text_frame, bg="white")
        row_name.pack(fill="x", pady=2)
        tk.Label(row_name, text="FULL NAME: ", font=("Arial", 8, "bold"), fg="#6B7280", bg="white").pack(side="left", anchor="w")
        tk.Label(row_name, text=name_str, font=("Arial", 10, "bold"), fg="#1F2937", bg="white").pack(side="left", anchor="w", padx=5)

    if field_choices["Email"].get():
        row_email = tk.Frame(text_frame, bg="white")
        row_email.pack(fill="x", pady=2)
        tk.Label(row_email, text="EMAIL ADDR: ", font=("Arial", 8, "bold"), fg="#6B7280", bg="white").pack(side="left", anchor="w")
        tk.Label(row_email, text=email_str, font=("Arial", 9), fg="#374151", bg="white").pack(side="left", anchor="w", padx=5)

    if field_choices["Phone"].get():
        row_phone = tk.Frame(text_frame, bg="white")
        row_phone.pack(fill="x", pady=2)
        tk.Label(row_phone, text="PHONE NO: ", font=("Arial", 8, "bold"), fg="#6B7280", bg="white").pack(side="left", anchor="w")
        tk.Label(row_phone, text=phone_str, font=("Arial", 9), fg="#374151", bg="white").pack(side="left", anchor="w", padx=5)

    if field_choices["Dates"].get():
        row_dates = tk.Frame(text_frame, bg="white")
        row_dates.pack(fill="x", pady=2)
        tk.Label(row_dates, text="ISSUED: ", font=("Arial", 8, "bold"), fg="#6B7280", bg="white").pack(side="left", anchor="w")
        tk.Label(row_dates, text=date_issued, font=("Arial", 9), fg="#374151", bg="white").pack(side="left", anchor="w", padx=(0, 15))

        tk.Label(row_dates, text="EXPIRES: ", font=("Arial", 8, "bold"), fg="#6B7280", bg="white").pack(side="left", anchor="w")
        tk.Label(row_dates, text=date_expires, font=("Arial", 9), fg="#EF4444", bg="white").pack(side="left", anchor="w")

    if field_choices["Address"].get():
        row_addr = tk.Frame(text_frame, bg="white")
        row_addr.pack(fill="x", pady=2)
        tk.Label(row_addr, text="ADDRESS: ", font=("Arial", 8, "bold"), fg="#6B7280", bg="white").pack(side="left", anchor="w")
        tk.Label(row_addr, text=address_str, font=("Arial", 9), fg="#374151", bg="white").pack(side="left", anchor="w", padx=5)

    if field_choices["Job"].get():
        row_job = tk.Frame(text_frame, bg="white")
        row_job.pack(fill="x", pady=2)
        tk.Label(row_job, text="JOB TITLE: ", font=("Arial", 8, "bold"), fg="#6B7280", bg="white").pack(side="left", anchor="w")
        tk.Label(row_job, text=job_str, font=("Arial", 9), fg="#374151", bg="white").pack(side="left", anchor="w", padx=5) 

    if field_choices["Company"].get():
        row_company = tk.Frame(text_frame, bg="white")
        row_company.pack(fill="x", pady=2)
        tk.Label(row_company, text="COMPANY: ", font=("Arial", 8, "bold"), fg="#6B7280", bg="white").pack(side="left", anchor="w")
        tk.Label(row_company, text=company_str, font=("Arial", 9), fg="#374151", bg="white").pack(side="left", anchor="w", padx=5)

    if field_choices["Date of Birth"].get():
        row_dob = tk.Frame(text_frame, bg="white")
        row_dob.pack(fill="x", pady=2)
        tk.Label(row_dob, text="Date of Birth: ", font=("Arial", 8, "bold"), fg="#6B7280", bg="white").pack(side="left", anchor="w")
        tk.Label(row_dob, text=dob_str, font=("Arial", 9), fg="#374151", bg="white").pack(side="left", anchor="w", padx=5) 

    if field_choices["Blood type"].get():
        row_blood = tk.Frame(text_frame, bg="white")
        row_blood.pack(fill="x", pady=2)
        tk.Label(row_blood, text="BLOOD TYPE: ", font=("Arial", 8, "bold"), fg="#6B7280", bg="white").pack(side="left", anchor="w")
        tk.Label(row_blood, text=blood_str, font=("Arial", 9), fg="#374151", bg="white").pack(side="left", anchor="w", padx=5) 

    if field_choices["Nation"].get():
        row_nation = tk.Frame(text_frame, bg="white")
        row_nation.pack(fill="x", pady=2)
        tk.Label(row_nation, text="NATION: ", font=("Arial", 8, "bold"), fg="#6B7280", bg="white").pack(side="left", anchor="w")
        tk.Label(row_nation, text=nation_str, font=("Arial", 9), fg="#374151", bg="white").pack(side="left", anchor="w", padx=5) 
                                              
    serial_no = f"ID-{random.randint(100000, 999999)}-{random.choice(['A', 'B', 'C', 'X'])}"

    security_row = tk.Frame(text_frame, bg="white")
    security_row.pack(fill="x", pady=(15, 0))
    tk.Label(security_row, text="STATUS: ACTIVE", font=("Arial", 7, "bold"), fg="#059669", bg="#E6F4EA", padx=4, pady=2).pack(side="left")
    tk.Label(security_row, text=f"SERIAL NO: {serial_no}", font=("Courier", 8, "bold"), fg="#9CA3AF", bg="white").pack(side="right", anchor="e")

    database.save_profile(name_str, email_str, phone_str, date_issued, date_expires, address_str, job_str, company_str, dob_str, blood_str, nation_str, serial_no)
    session_counter.set(session_counter.get() + 1)
    count_label.config(text=f"Profiles Generated This Session: {session_counter.get()}")

def show_records_log(card_container, field_choices):
    for widget in card_container.winfo_children():
        widget.destroy()
    saved_data = database.fetch_all_profiles()

    if not saved_data:
        tk.Label(card_container, text="No records stored yet!", font=("Arial", 10, "italic"), fg="#9CA3AF", bg="white").pack(pady=40)
        return

    scrollbar_y = tk.Scrollbar(card_container, orient="vertical")
    scrollbar_y.pack(side="right", fill="y")

    scrollbar_x = tk.Scrollbar(card_container, orient="horizontal")
    scrollbar_x.pack(side="bottom", fill="x")

    canvas = tk.Canvas(card_container, bg="white", bd=0, highlightthickness=0, 
                       yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set)
    canvas.pack(side="left", fill="both", expand=True)

    scrollbar_y.config(command=canvas.yview)
    scrollbar_x.config(command=canvas.xview)

    scroll_frame = tk.Frame(canvas, bg="white")
    
    canvas_window = canvas.create_window((0, 0), window=scroll_frame, anchor="nw")

    for record in saved_data:
        p_id, name, email, phone, issue_date, expiry_date, address, job_title, company, dob, blood_type, nationality, serial_no = record
        
        items = []
        items.append(f"[{serial_no}]")

        if field_choices["Name"].get(): items.append(name)
        if field_choices["Email"].get(): items.append(email)
        if field_choices["Phone"].get(): items.append(phone)
        if field_choices["Dates"].get(): items.append(f"Issued: {issue_date} | Expires: {expiry_date}")
        if field_choices["Address"].get(): items.append(address)
        if field_choices["Job"].get(): items.append(job_title)
        if field_choices["Company"].get(): items.append(company)
        if field_choices["Date of Birth"].get(): items.append(dob)
        if field_choices["Blood type"].get(): items.append(blood_type)
        if field_choices["Nation"].get(): items.append(nationality)
        
        log_row = " | ".join(items)
        tk.Label(scroll_frame, text=log_row, font=("Courier", 7), fg="black", bg="white", anchor="w").pack(side="top", anchor="w", padx=10, pady=2)
    scroll_frame.update_idletasks()
    canvas.config(scrollregion=canvas.bbox("all"))

def show_dashboard():
    clear_window()

    dashboard_title = tk.Label(window, text="Fake Data Generator Dashboard", font=("Arial", 14, "bold"))
    dashboard_title.pack(pady=20)

    session_counter = tk.IntVar(value=0)

    count_label = tk.Label(window, text="Profiles Generated This Session: 0", font=("Arial", 10, "bold"), fg="#2563EB")
    count_label.pack(pady=5)

    checkbox_frame = tk.Frame(window)
    checkbox_frame.pack(pady=5)

    field_choices = {}
    field_choices["Name"] = tk.BooleanVar(value=True)
    field_choices["Email"] = tk.BooleanVar(value=True)
    field_choices["Phone"] = tk.BooleanVar(value=True)
    field_choices["Dates"] = tk.BooleanVar(value=True)
    field_choices["Address"] = tk.BooleanVar(value=True)
    field_choices["Job"] = tk.BooleanVar(value=True)
    field_choices["Company"] = tk.BooleanVar(value=True)
    field_choices["Date of Birth"] = tk.BooleanVar(value=True)
    field_choices["Blood type"] = tk.BooleanVar(value=True)
    field_choices["Nation"] = tk.BooleanVar(value=True)

    row1_frame = tk.Frame(checkbox_frame)
    row1_frame.pack(side="top", fill="x", pady=2)
    tk.Checkbutton(row1_frame, text="Name", variable=field_choices["Name"]).pack(side="left", padx=5)
    tk.Checkbutton(row1_frame, text="Email", variable=field_choices["Email"]).pack(side="left", padx=5)
    tk.Checkbutton(row1_frame, text="Phone", variable=field_choices["Phone"]).pack(side="left", padx=5)
    tk.Checkbutton(row1_frame, text="Dates", variable=field_choices["Dates"]).pack(side="left", padx=5)
    tk.Checkbutton(row1_frame, text="Address", variable=field_choices["Address"]).pack(side="left", padx=5)

    row2_frame = tk.Frame(checkbox_frame)
    row2_frame.pack(side="top", fill="x", pady=2)
    tk.Checkbutton(row2_frame, text="Job", variable=field_choices["Job"]).pack(side="left", padx=5)
    tk.Checkbutton(row2_frame, text="Company", variable=field_choices["Company"]).pack(side="left", padx=5)
    tk.Checkbutton(row2_frame, text="Date of Birth", variable=field_choices["Date of Birth"]).pack(side="left", padx=5)
    tk.Checkbutton(row2_frame, text="Blood type", variable=field_choices["Blood type"]).pack(side="left", padx=5)
    tk.Checkbutton(row2_frame, text="Nation", variable=field_choices["Nation"]).pack(side="left", padx=5)

    card_container = tk.Frame(window, bg="white", width=450, height=380, bd=2, relief="groove")
    card_container.pack(pady=10)
    card_container.pack_propagate(False)

    generate_btn = tk.Button(window, text="Generate Fresh Profile Info", font=("Arial", 11), command=lambda: generate_and_update(card_container, field_choices, session_counter, count_label))
    generate_btn.pack(pady=10)

    view_log_btn = tk.Button(window, text="View Saved Records Log", font=("Arial", 11), command=lambda: show_records_log(card_container, field_choices))
    view_log_btn.pack(pady=5)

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
window.geometry("600x680")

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