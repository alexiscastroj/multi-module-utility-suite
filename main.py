import sys
sys.path.insert(0, 'faker_lib.zip')
import tkinter as tk
import database
from faker import Faker
import random
import urllib.request
import urllib.parse
import json

fake = Faker()

database.init_db()

THEME = {
    "bg_main": "#0B0E14",
    "bg_card": "#141923",
    "bg_input": "#090C10",
    "border": "#2A3447",
    "text_title": "#F8FAFC",
    "text_body": "#CBD5E1",
    "text_muted": "#94A3B8",
    "soul_bg": "#1E293B",
    "soul_accent": "#38BDF8",
    "soul_hover": "#0284C7",
    "crimson_bg": "#27231D", 
    "crimson_fg": "#FDE68A", 
    "crimson_hover": "#443B2C"
}

def clear_window():
    for widget in window.winfo_children():
        widget.destroy()

#GRADIENTS FOR THEME
def apply_hk_gradient(win):
    bg_canvas = tk.Canvas(win, width=680, height=720, highlightthickness=0, bd=0)
    bg_canvas.place(x=0, y=0)

    r1, g1, b1 = (7, 9, 14)
    r2, g2, b2 = (22, 34, 56)
    steps = 90
    for i in range(steps):
        r = int(r1 + (r2 - r1) * i / steps)
        g = int(g1 + (g2 - g1) * i / steps)
        b = int(b1 + (b2 - b1) * i / steps)
        color = f"#{r:02x}{g:02x}{b:02x}"
        y1 = int(i * 720 / steps)
        y2 = int((i + 1) * 720 / steps) + 1
        bg_canvas.create_rectangle(0, y1, 680, y2, fill=color, outline="")

#HOLLOWKNIGHT AESTHETICS
def create_hk_divider(parent, bg_color):
    div = tk.Canvas(parent, width=320, height=18, bg=bg_color, highlightthickness=0)
    div.create_line(20, 9, 142, 9, fill=THEME["border"], width=1.5)
    div.create_line(178, 9, 300, 9, fill=THEME["border"], width=1.5)
    div.create_polygon(160, 2, 168, 9, 160, 16, 152, 9, fill=THEME["soul_accent"], outline=THEME["text_title"], width=1)
    return div

def show_hk_popup(title, message, kind="info"):
    popup = tk.Toplevel(window)
    popup.title(title)
    popup.configure(bg=THEME["bg_card"])
    popup.resizable(False, False)
    popup.transient(window)

    accent = THEME["crimson_fg"] if kind in ("error", "warning") else THEME["soul_accent"]
    btn_bg = THEME["crimson_bg"] if kind in ("error", "warning") else THEME["soul_bg"]
    btn_hover = THEME["crimson_hover"] if kind in ("error", "warning") else THEME["soul_hover"]

    outer = tk.Frame(popup, bg=THEME["bg_card"], highlightbackground=accent, highlightthickness=2, padx=26, pady=20)
    outer.pack(fill="both", expand=True)

    tk.Label(outer, text=f"✦ {title.upper()} ✦", font=("Georgia", 11, "bold"), bg=THEME["bg_card"], fg=accent).pack(pady=(0, 8))
    tk.Label(outer, text=message, font=("Georgia", 10), bg=THEME["bg_card"], fg=THEME["text_title"], wraplength=300, justify="center").pack(pady=(0, 16))

    ok_btn = create_rounded_button(outer, "Dismiss", popup.destroy, btn_bg, accent, btn_hover, width=120, height=32, border_color=accent)
    ok_btn.pack()

    popup.update_idletasks()
    x = window.winfo_x() + (window.winfo_width() - popup.winfo_width()) // 2
    y = window.winfo_y() + (window.winfo_height() - popup.winfo_height()) // 2
    popup.geometry(f"+{x}+{y}")
    popup.update()
    popup.grab_set()
    window.wait_window(popup)

#URL FUNCTIONS
def shorten_action(long_url_entry, result_label):
    long_link = long_url_entry.get().strip()
    if long_link == "":
        show_hk_popup("Input Error", "Field Empty!", "warning")
        return
    if not long_link.startswith(("http://", "https://")) or long_link in ("http://", "https://"):
        show_hk_popup("Input Error", "Invalid Link!", "warning")
        return
    encoded_url = urllib.parse.quote(long_link, safe="")
    api_url = f"http://tinyurl.com/api-create.php?url={encoded_url}"
    short_link = urllib.request.urlopen(api_url, timeout=5).read().decode("utf-8")
    database.save_url(long_link, short_link)
    result_label.config(text=short_link)

def copy_action(result_label):
    short_link = result_label.cget("text")
    if not short_link.startswith("https://"):
        show_hk_popup("Copy Error", "Generate a short URL first!", "error")
        return
    window.clipboard_clear()
    window.clipboard_append(short_link)
    show_hk_popup("Copied", "Short URL copied to clipboard!", "info")

def show_url_log(card_container):
    for widget in card_container.winfo_children():
        widget.destroy()
    saved_urls = database.fetch_all_url()

    if not saved_urls:
        tk.Label(card_container, text="No url stored yet!", font=("Georgia", 10, "italic"), fg=THEME["text_muted"], bg=THEME["bg_card"]).pack(pady=40)
        return

    header = tk.Label(card_container, text="✦ HALLOWNEST URL ARCHIVES ✦", font=("Georgia", 10, "bold"), bg=THEME["soul_bg"], fg=THEME["soul_accent"])
    header.pack(fill="x", ipady=6)

    scrollbar_y = tk.Scrollbar(card_container, orient="vertical")
    scrollbar_y.pack(side="right", fill="y")

    scrollbar_x = tk.Scrollbar(card_container, orient="horizontal")
    scrollbar_x.pack(side="bottom", fill="x")

    log_box = tk.Text(
        card_container, bg=THEME["bg_card"], fg=THEME["text_title"],
        font=("Courier", 9), relief="flat", bd=0, highlightthickness=0,
        wrap="none", padx=10, pady=6, cursor="xterm",
        selectbackground=THEME["soul_accent"], selectforeground=THEME["bg_main"],
        yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set
    )
    log_box.pack(side="left", fill="both", expand=True)

    scrollbar_y.config(command=log_box.yview)
    scrollbar_x.config(command=log_box.xview)

    log_box.tag_configure("accent", foreground=THEME["soul_accent"], font=("Courier", 9, "bold"))
    log_box.tag_configure("even", background=THEME["bg_card"])
    log_box.tag_configure("odd", background="#1B2230")

    for idx, record in enumerate(saved_urls):
        p_id, url_long, url_short = record
        row_tag = "even" if idx % 2 == 0 else "odd"
        log_box.insert("end", f" {url_short}", ("accent", row_tag))
        log_box.insert("end", f"  │  {url_long} \n", (row_tag,))

    log_box.tag_raise("sel")
    log_box.bind("<Button-1>", lambda e: log_box.focus_set())

    def copy_selection(event=None):
        if log_box.tag_ranges("sel"):
            window.clipboard_clear()
            window.clipboard_append(log_box.get("sel.first", "sel.last"))
        return "break"

    log_box.bind("<Control-c>", copy_selection)
    log_box.bind("<Control-C>", copy_selection)

    log_box.config(state="disabled")

def show_url_shortener():
    clear_window()
    apply_hk_gradient(window)
    window.configure(bg="#F3F4F6")

    top_bar = tk.Frame(window, bg="#07090E")
    top_bar.pack(fill="x", padx=15, pady=(12, 0))

    back_btn = create_rounded_button(top_bar, "Back to Menu", show_dashboard, THEME["bg_card"], THEME["text_body"], THEME["soul_bg"], width=110, height=28, radius=14, border_color=THEME["border"])
    back_btn.pack(side="left")

    logout_button = create_rounded_button(top_bar, "Logout", show_login, THEME["crimson_bg"], THEME["crimson_fg"], THEME["crimson_hover"], width=80, height=28, radius=14, border_color=THEME["crimson_fg"])
    logout_button.pack(side="right")

    url_frame = tk.Frame(window, bg=THEME["bg_card"], padx=35, pady=20, highlightbackground=THEME["border"], highlightthickness=2)
    url_frame.pack(pady=20)

    url_shortener = tk.Label(url_frame, text="✦ URL SHORTENER ✦", font=("Georgia", 15, "bold"), bg=THEME["bg_card"], fg=THEME["text_title"])
    url_shortener.pack(pady=(0, 10))
    create_hk_divider(url_frame, THEME["bg_card"]).pack(pady=(0, 12))

    long_url_label = tk.Label(url_frame, text="Enter Long URL:", font=("Georgia", 10, "bold"), bg=THEME["bg_card"], fg=THEME["text_muted"])
    long_url_label.pack(anchor="w", pady=(0, 4))

    long_url_entry = tk.Entry(url_frame, width=40, font=("Georgia", 11), relief="flat", bg=THEME["bg_input"], fg=THEME["text_title"], insertbackground=THEME["soul_accent"], highlightbackground=THEME["border"], highlightthickness=1)
    long_url_entry.pack(ipady=5, pady=(0, 10))

    shorten_url_button = create_rounded_button(url_frame, "Shorten URL", lambda: shorten_action(long_url_entry, result_label), THEME["soul_bg"], THEME["soul_accent"], THEME["soul_hover"], border_color=THEME["soul_accent"])
    shorten_url_button.pack(pady=6)

    copy_short_url_button = create_rounded_button(url_frame, "Copy Short URL", lambda: copy_action(result_label), THEME["bg_input"], THEME["text_body"], THEME["soul_bg"], border_color=THEME["border"])
    copy_short_url_button.pack(pady=6)

    result_label = tk.Label(url_frame, text="Short URL will appear here", font=("Georgia", 10, "bold"), fg=THEME["soul_accent"], bg=THEME["bg_card"])
    result_label.pack(pady=8)

    view_urls_btn = create_rounded_button(url_frame, "View Saved URLs", lambda: show_url_log(url_log_container), THEME["bg_input"], THEME["text_muted"], THEME["soul_bg"], border_color=THEME["border"])
    view_urls_btn.pack(pady=(4, 0))

    url_log_container = tk.Frame(window, bg=THEME["bg_card"], width=500, height=180, highlightbackground=THEME["border"], highlightthickness=2)
    url_log_container.pack(pady=(0, 15))
    url_log_container.pack_propagate(False)

#SMS & EMAIL FUNCTIONS
def dispatch_brevo_api(recipient, subject, body):
    api_key = ""
    sender_email = ""

    req = urllib.request.Request(
        "https://api.brevo.com/v3/smtp/email",
        data=json.dumps({
            "sender": {"name": "Utilities Hub", "email": sender_email},
            "to": [{"email": recipient}],
            "subject": subject if subject else "(No Subject)",
            "textContent": body
        }).encode("utf-8"),
        headers={
            "accept": "application/json",
            "api-key": api_key,
            "content-type": "application/json",
            "User-Agent": "Mozilla/5.0"
        },
        method="POST"
    )
    with urllib.request.urlopen(req, timeout=10) as res:
        return res.status

def dispatch_email_api(recipient, subject, body):
    api_token = ""
    sandbox_id = ""

    req = urllib.request.Request(
        f"https://sandbox.api.mailtrap.io/api/send/{sandbox_id}",
        data=json.dumps({
            "from": {"email": "utilities@hallownest.demo", "name": "Utilities Hub"},
            "to": [{"email": recipient}],
            "subject": subject if subject else "(No Subject)",
            "text": body
        }).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {api_token}",
            "Content-Type": "application/json",
            "User-Agent": "Mozilla/5.0"
        },
        method="POST"
    )
    with urllib.request.urlopen(req, timeout=10) as res:
        return res.status
    
def dispatch_sms_api(recipient, body):
    api_key = "".strip()
    base_url = "".strip()  # e.g. ://infobip.com

    # Convert local PH format (0917...) to international format (63917...)
    phone = "63" + recipient[1:] if recipient.startswith("09") else recipient

    req = urllib.request.Request(
        f"https://{base_url}/sms/2/text/advanced",
        data=json.dumps({
            "messages": [{
                "destinations": [{"to": phone}],
                "from": "ServiceSMS",
                "text": body
            }]
        }).encode("utf-8"),
        headers={
            "Authorization": f"App {api_key}",
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "Mozilla/5.0"
        },
        method="POST"
    )
    with urllib.request.urlopen(req, timeout=10) as res:
        return res.status

def dispatch_telegram_api(recipient, body):
    bot_token = "".strip()
    chat_id = recipient if recipient.lstrip("-").isdigit() else "".strip()

    req = urllib.request.Request(
        f"https://api.telegram.org/bot{bot_token}/sendMessage",
        data=json.dumps({
            "chat_id": chat_id,
            "text": f"✦ Utilities Hub Alert ✦\n\n{body}"
        }).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )
    with urllib.request.urlopen(req, timeout=10) as res:
        return res.status

def send_message(mode_var, recipient_entry, subject_entry, body_text):
    msg_type = mode_var.get()
    recipient = recipient_entry.get().strip()
    subject = subject_entry.get().strip()
    body = body_text.get("1.0", "end").strip()

    if recipient == "" or body == "":
        show_hk_popup("Input Error", "Recipient and Message cannot be empty!", "warning")
        return
    if msg_type in ("Brevo Email", "Mailtrap Sandbox") and "@" not in recipient:
        show_hk_popup("Input Error", "Please enter a valid email address!", "warning")
        return
    if msg_type == "Infobip SMS" and not recipient.isdigit():
        show_hk_popup("Input Error", "Please enter digits only for SMS!", "warning")
        return

    try:
        if msg_type == "Brevo Email":
            dispatch_brevo_api(recipient, subject, body)
        elif msg_type == "Mailtrap Sandbox":
            dispatch_email_api(recipient, subject, body)
        elif msg_type == "Infobip SMS":
            dispatch_sms_api(recipient, body)
        else:
            dispatch_telegram_api(recipient, body)
    except Exception as err:
        show_hk_popup("API Error", f"Failed to send {msg_type}: {err}", "error")
        return

    database.save_message(msg_type, recipient, subject, body)
    recipient_entry.delete(0, "end")
    subject_entry.delete(0, "end")
    body_text.delete("1.0", "end")
    show_hk_popup("Sent", f"{msg_type} dispatched via API and logged!", "info")

def show_message_log(card_container):
    for widget in card_container.winfo_children():
        widget.destroy()
    saved_msgs = database.fetch_all_message()

    if not saved_msgs:
        tk.Label(card_container, text="No messages sent yet!", font=("Georgia", 10, "italic"), fg=THEME["text_muted"], bg=THEME["bg_card"]).pack(pady=35)
        return

    header = tk.Label(card_container, text="✦ DISPATCH ARCHIVES ✦", font=("Georgia", 10, "bold"), bg=THEME["soul_bg"], fg=THEME["soul_accent"])
    header.pack(fill="x", ipady=5)

    scrollbar_y = tk.Scrollbar(card_container, orient="vertical")
    scrollbar_y.pack(side="right", fill="y")

    scrollbar_x = tk.Scrollbar(card_container, orient="horizontal")
    scrollbar_x.pack(side="bottom", fill="x")

    log_box = tk.Text(
        card_container, bg=THEME["bg_card"], fg=THEME["text_title"],
        font=("Courier", 9), relief="flat", bd=0, highlightthickness=0,
        wrap="none", padx=10, pady=6, cursor="xterm",
        selectbackground=THEME["soul_accent"], selectforeground=THEME["bg_main"],
        yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set
    )
    log_box.pack(side="left", fill="both", expand=True)

    scrollbar_y.config(command=log_box.yview)
    scrollbar_x.config(command=log_box.xview)

    log_box.tag_configure("accent", foreground=THEME["soul_accent"], font=("Courier", 9, "bold"))
    log_box.tag_configure("even", background=THEME["bg_card"])
    log_box.tag_configure("odd", background="#1B2230")

    for idx, record in enumerate(saved_msgs):
        m_id, msg_type, recipient, subject, body = record
        row_tag = "even" if idx % 2 == 0 else "odd"
        subj_part = f"Subject: {subject} │ " if subject else ""
        log_box.insert("end", f" [{msg_type}] {recipient}", ("accent", row_tag))
        log_box.insert("end", f"  │  {subj_part}{body} \n", (row_tag,))

    log_box.tag_raise("sel")
    log_box.bind("<Button-1>", lambda e: log_box.focus_set())

    def copy_selection(event=None):
        if log_box.tag_ranges("sel"):
            window.clipboard_clear()
            window.clipboard_append(log_box.get("sel.first", "sel.last"))
        return "break"

    log_box.bind("<Control-c>", copy_selection)
    log_box.bind("<Control-C>", copy_selection)
    log_box.config(state="disabled")

def show_sms_email():
    clear_window()
    apply_hk_gradient(window)
    window.configure(bg=THEME["bg_main"])

    top_bar = tk.Frame(window, bg="#07090E")
    top_bar.pack(fill="x", padx=15, pady=(12, 0))

    back_btn = create_rounded_button(top_bar, "Back to Menu", show_dashboard, THEME["bg_card"], THEME["text_body"], THEME["soul_bg"], width=110, height=28, radius=14, border_color=THEME["border"])
    back_btn.pack(side="left")

    logout_button = create_rounded_button(top_bar, "Logout", show_login, THEME["crimson_bg"], THEME["crimson_fg"], THEME["crimson_hover"], width=80, height=28, radius=14, border_color=THEME["crimson_fg"])
    logout_button.pack(side="right")

    msg_frame = tk.Frame(window, bg=THEME["bg_card"], width=480, highlightbackground=THEME["border"], highlightthickness=2)
    msg_frame.pack(pady=10)

    header_bar = tk.Label(msg_frame, text="✦ SMS & EMAIL DISPATCHER ✦", font=("Georgia", 11, "bold"), bg=THEME["soul_bg"], fg=THEME["soul_accent"])
    header_bar.pack(fill="x", ipady=8)

    form_body = tk.Frame(msg_frame, bg=THEME["bg_card"], padx=28, pady=14)
    form_body.pack(fill="both")

    mode_var = tk.StringVar(value="Brevo Email")
    radio_frame = tk.Frame(form_body, bg=THEME["bg_card"])
    radio_frame.pack(pady=(0, 8))

    def update_mode():
        active = mode_var.get()
        buttons = (
            (brevo_rb, "Brevo Email"),
            (mailtrap_rb, "Mailtrap Sandbox"),
            (infobip_rb, "Infobip SMS"),
            (telegram_rb, "Telegram")
        )
        for btn, val in buttons:
            if active == val:
                btn.config(bg=THEME["soul_accent"], fg=THEME["bg_main"], selectcolor=THEME["soul_accent"])
            else:
                btn.config(bg=THEME["bg_input"], fg=THEME["text_muted"], selectcolor=THEME["bg_input"])

        if active in ("Infobip SMS", "Telegram"):
            subject_entry.delete(0, "end")
            subject_entry.config(state="disabled", disabledbackground="#06080B")
        else:
            subject_entry.config(state="normal", bg=THEME["bg_input"])

    brevo_rb = tk.Radiobutton(radio_frame, text="✉ Brevo", variable=mode_var, value="Brevo Email", command=update_mode, indicatoron=0, width=9, pady=5, font=("Georgia", 8, "bold"), relief="flat", cursor="hand2")
    brevo_rb.pack(side="left", padx=3)

    mailtrap_rb = tk.Radiobutton(radio_frame, text="🧪 Sandbox", variable=mode_var, value="Mailtrap Sandbox", command=update_mode, indicatoron=0, width=10, pady=5, font=("Georgia", 8, "bold"), relief="flat", cursor="hand2")
    mailtrap_rb.pack(side="left", padx=3)

    infobip_rb = tk.Radiobutton(radio_frame, text="📱 Infobip", variable=mode_var, value="Infobip SMS", command=update_mode, indicatoron=0, width=10, pady=5, font=("Georgia", 8, "bold"), relief="flat", cursor="hand2")
    infobip_rb.pack(side="left", padx=3)

    telegram_rb = tk.Radiobutton(radio_frame, text="✈ Telegram", variable=mode_var, value="Telegram", command=update_mode, indicatoron=0, width=11, pady=5, font=("Georgia", 8, "bold"), relief="flat", cursor="hand2")
    telegram_rb.pack(side="left", padx=3)

    recipient_label = tk.Label(form_body, text="Recipient (Email or Phone):", font=("Georgia", 9, "bold"), bg=THEME["bg_card"], fg=THEME["text_muted"])
    recipient_label.pack(anchor="w", pady=(3, 2))

    recipient_entry = tk.Entry(form_body, font=("Georgia", 10), relief="flat", bg=THEME["bg_input"], fg=THEME["text_title"], insertbackground=THEME["soul_accent"], highlightbackground=THEME["border"], highlightthickness=1)
    recipient_entry.pack(fill="x", ipady=4, pady=(0, 6))

    subject_label = tk.Label(form_body, text="Subject (Email only):", font=("Georgia", 9, "bold"), bg=THEME["bg_card"], fg=THEME["text_muted"])
    subject_label.pack(anchor="w", pady=(3, 2))

    subject_entry = tk.Entry(form_body, font=("Georgia", 10), relief="flat", bg=THEME["bg_input"], fg=THEME["text_title"], insertbackground=THEME["soul_accent"], highlightbackground=THEME["border"], highlightthickness=1)
    subject_entry.pack(fill="x", ipady=4, pady=(0, 6))

    update_mode()

    body_label = tk.Label(form_body, text="Message:", font=("Georgia", 9, "bold"), bg=THEME["bg_card"], fg=THEME["text_muted"])
    body_label.pack(anchor="w", pady=(3, 2))

    body_text = tk.Text(form_body, height=3, font=("Georgia", 10), relief="flat", bg=THEME["bg_input"], fg=THEME["text_title"], insertbackground=THEME["soul_accent"], highlightbackground=THEME["border"], highlightthickness=1, padx=6, pady=4)
    body_text.pack(fill="x", pady=(0, 10))

    btn_row = tk.Frame(form_body, bg=THEME["bg_card"])
    btn_row.pack(pady=2)

    send_btn = create_rounded_button(btn_row, "Send Message", lambda: send_message(mode_var, recipient_entry, subject_entry, body_text), THEME["soul_bg"], THEME["soul_accent"], THEME["soul_hover"], width=190, height=34, border_color=THEME["soul_accent"])
    send_btn.pack(side="left", padx=5)

    view_msg_btn = create_rounded_button(btn_row, "View Sent Log", lambda: show_message_log(msg_log_container), THEME["bg_input"], THEME["text_body"], THEME["soul_bg"], width=190, height=34, border_color=THEME["border"])
    view_msg_btn.pack(side="left", padx=5)

    msg_log_container = tk.Frame(window, bg=THEME["bg_card"], width=500, height=165, highlightbackground=THEME["border"], highlightthickness=2)
    msg_log_container.pack(pady=(0, 12))
    msg_log_container.pack_propagate(False)


#FAKE DATA FUNCTIONS
def generate_and_update(card_container, field_choices, session_counter, count_label):
    if not any(var.get() for var in field_choices.values()):
        show_hk_popup("Selection Required", "Please select one field before generating!", "error")
        return
    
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
    dob_str = f"{dob_month:02d}/{dob_day:02d}/{dob_year}"

    blood_str = random.choice(["A+", "A-", "B+", "B-", "AB+", "O+", "O-"])
    nation_str = random.choice(["USA", "CAN", "GBR", "AUS", "DEU", "FRA", "JPN"])

    card_header = tk.Label(card_container, text="✦ DATA ✦", font=("Georgia", 11, "bold"), bg=THEME["soul_bg"], fg=THEME["soul_accent"])
    card_header.pack(fill="x", ipady=8, pady=(0, 15))
    card_body = tk.Frame(card_container, bg=THEME["bg_card"])

    avatar_frame = tk.Frame(card_body, bg=THEME["bg_input"], width=88, height=92, highlightbackground=THEME["soul_accent"], highlightthickness=1)
    avatar_frame.pack(side="left", anchor="n", padx=(0, 15))
    avatar_frame.pack_propagate(False)

    avatar_color = random.choice(["#38BDF8", "#818CF8", "#34D399", "#F43F5E", "#FBBF24"])
    for row_idx in range(4):
        for col_idx in range(4):
            is_colored = random.choice([True, False])
            pixel_bg = avatar_color if is_colored else THEME["bg_card"]

            pixel = tk.Frame(avatar_frame, bg=pixel_bg, width=20, height=21)
            pixel.place(x=col_idx * 21 + 2, y=row_idx * 22 + 2)

    card_body.pack(fill="both", expand=False, padx=15, pady=10)
    
    text_frame = tk.Frame(card_body, bg=THEME["bg_card"])
    text_frame.pack(side="left", fill="both", expand=False)

    if field_choices["Name"].get():
        row_name = tk.Frame(text_frame, bg=THEME["bg_card"])
        row_name.pack(fill="x", pady=2)
        tk.Label(row_name, text="FULL NAME: ", font=("Georgia", 8, "bold"), fg=THEME["text_muted"], bg=THEME["bg_card"]).pack(side="left", anchor="w")
        tk.Label(row_name, text=name_str, font=("Georgia", 10, "bold"), fg=THEME["text_title"], bg=THEME["bg_card"]).pack(side="left", anchor="w", padx=5)

    if field_choices["Email"].get():
        row_email = tk.Frame(text_frame, bg=THEME["bg_card"])
        row_email.pack(fill="x", pady=2)
        tk.Label(row_email, text="EMAIL ADDR: ", font=("Georgia", 8, "bold"), fg=THEME["text_muted"], bg=THEME["bg_card"]).pack(side="left", anchor="w")
        tk.Label(row_email, text=email_str, font=("Georgia", 9), fg=THEME["text_body"], bg=THEME["bg_card"]).pack(side="left", anchor="w", padx=5)

    if field_choices["Phone"].get():
        row_phone = tk.Frame(text_frame, bg=THEME["bg_card"])
        row_phone.pack(fill="x", pady=2)
        tk.Label(row_phone, text="PHONE NO: ", font=("Georgia", 8, "bold"), fg=THEME["text_muted"], bg=THEME["bg_card"]).pack(side="left", anchor="w")
        tk.Label(row_phone, text=phone_str, font=("Georgia", 9), fg=THEME["text_body"], bg=THEME["bg_card"]).pack(side="left", anchor="w", padx=5)

    if field_choices["Dates"].get():
        row_dates = tk.Frame(text_frame, bg=THEME["bg_card"])
        row_dates.pack(fill="x", pady=2)
        tk.Label(row_dates, text="ISSUED: ", font=("Georgia", 8, "bold"), fg=THEME["text_muted"], bg=THEME["bg_card"]).pack(side="left", anchor="w")
        tk.Label(row_dates, text=date_issued, font=("Georgia", 9), fg=THEME["text_body"], bg=THEME["bg_card"]).pack(side="left", anchor="w", padx=(0, 15))

        tk.Label(row_dates, text="EXPIRES: ", font=("Georgia", 8, "bold"), fg=THEME["text_muted"], bg=THEME["bg_card"]).pack(side="left", anchor="w")
        tk.Label(row_dates, text=date_expires, font=("Georgia", 9), fg=THEME["crimson_fg"], bg=THEME["bg_card"]).pack(side="left", anchor="w")

    if field_choices["Address"].get():
        row_addr = tk.Frame(text_frame, bg=THEME["bg_card"])
        row_addr.pack(fill="x", pady=2)
        tk.Label(row_addr, text="ADDRESS: ", font=("Georgia", 8, "bold"), fg=THEME["text_muted"], bg=THEME["bg_card"]).pack(side="left", anchor="w")
        tk.Label(row_addr, text=address_str, font=("Georgia", 9), fg=THEME["text_body"], bg=THEME["bg_card"]).pack(side="left", anchor="w", padx=5)

    if field_choices["Job"].get():
        row_job = tk.Frame(text_frame, bg=THEME["bg_card"])
        row_job.pack(fill="x", pady=2)
        tk.Label(row_job, text="JOB TITLE: ", font=("Georgia", 8, "bold"), fg=THEME["text_muted"], bg=THEME["bg_card"]).pack(side="left", anchor="w")
        tk.Label(row_job, text=job_str, font=("Georgia", 9), fg=THEME["text_body"], bg=THEME["bg_card"]).pack(side="left", anchor="w", padx=5) 

    if field_choices["Company"].get():
        row_company = tk.Frame(text_frame, bg=THEME["bg_card"])
        row_company.pack(fill="x", pady=2)
        tk.Label(row_company, text="COMPANY: ", font=("Georgia", 8, "bold"), fg=THEME["text_muted"], bg=THEME["bg_card"]).pack(side="left", anchor="w")
        tk.Label(row_company, text=company_str, font=("Georgia", 9), fg=THEME["text_body"], bg=THEME["bg_card"]).pack(side="left", anchor="w", padx=5)

    if field_choices["Date of Birth"].get():
        row_dob = tk.Frame(text_frame, bg=THEME["bg_card"])
        row_dob.pack(fill="x", pady=2)
        tk.Label(row_dob, text="DATE OF BIRTH: ", font=("Georgia", 8, "bold"), fg=THEME["text_muted"], bg=THEME["bg_card"]).pack(side="left", anchor="w")
        tk.Label(row_dob, text=dob_str, font=("Georgia", 9), fg=THEME["text_body"], bg=THEME["bg_card"]).pack(side="left", anchor="w", padx=5) 

    if field_choices["Blood type"].get():
        row_blood = tk.Frame(text_frame, bg=THEME["bg_card"])
        row_blood.pack(fill="x", pady=2)
        tk.Label(row_blood, text="BLOOD TYPE: ", font=("Georgia", 8, "bold"), fg=THEME["text_muted"], bg=THEME["bg_card"]).pack(side="left", anchor="w")
        tk.Label(row_blood, text=blood_str, font=("Georgia", 9), fg=THEME["text_body"], bg=THEME["bg_card"]).pack(side="left", anchor="w", padx=5) 

    if field_choices["Nation"].get():
        row_nation = tk.Frame(text_frame, bg=THEME["bg_card"])
        row_nation.pack(fill="x", pady=2)
        tk.Label(row_nation, text="NATION: ", font=("Georgia", 8, "bold"), fg=THEME["text_muted"], bg=THEME["bg_card"]).pack(side="left", anchor="w")
        tk.Label(row_nation, text=nation_str, font=("Georgia", 9), fg=THEME["text_body"], bg=THEME["bg_card"]).pack(side="left", anchor="w", padx=5) 
                                              
    serial_no = f"ID-{random.randint(100000, 999999)}-{random.choice(['A', 'B', 'C', 'X'])}"

    database.save_profile(name_str, email_str, phone_str, date_issued, date_expires, address_str, job_str, company_str, dob_str, blood_str, nation_str, serial_no)
    session_counter.set(session_counter.get() + 1)
    count_label.config(text=f"Profiles Generated This Session: {session_counter.get()}")

def show_records_log(card_container, field_choices):
    for widget in card_container.winfo_children():
        widget.destroy()
    saved_data = database.fetch_all_profiles()

    if not saved_data:
        tk.Label(card_container, text="No records stored yet!", font=("Georgia", 10, "italic"), fg=THEME["text_muted"], bg=THEME["bg_card"]).pack(pady=40)
        return
    
    header = tk.Label(card_container, text="✦ ARCHIVES ✦", font=("Georgia", 10, "bold"), bg=THEME["soul_bg"], fg=THEME["soul_accent"])
    header.pack(fill="x", ipady=6)

    scrollbar_y = tk.Scrollbar(card_container, orient="vertical")
    scrollbar_y.pack(side="right", fill="y")

    scrollbar_x = tk.Scrollbar(card_container, orient="horizontal")
    scrollbar_x.pack(side="bottom", fill="x")

    log_box = tk.Text(
        card_container, bg=THEME["bg_card"], fg=THEME["text_title"],
        font=("Courier", 9), relief="flat", bd=0, highlightthickness=0,
        wrap="none", padx=10, pady=6, cursor="xterm",
        selectbackground=THEME["soul_accent"], selectforeground=THEME["bg_main"],
        yscrollcommand=scrollbar_y.set, xscrollcommand=scrollbar_x.set
    )
    log_box.pack(side="left", fill="both", expand=True)

    scrollbar_y.config(command=log_box.yview)
    scrollbar_x.config(command=log_box.xview)

    log_box.tag_configure("even", background=THEME["bg_card"])
    log_box.tag_configure("odd", background="#1B2230")

    for idx, record in enumerate(saved_data):
        p_id, name, email, phone, issue_date, expiry_date, address, job_title, company, dob, blood_type, nationality, serial_no = record
        row_tag = "even" if idx % 2 == 0 else "odd"

        items = []
        if field_choices["Name"].get(): items.append(name)
        if field_choices["Email"].get(): items.append(email)
        if field_choices["Phone"].get(): items.append(phone)
        if field_choices["Dates"].get(): items.append(f"Issued: {issue_date} | Exp: {expiry_date}")
        if field_choices["Address"].get(): items.append(address)
        if field_choices["Job"].get(): items.append(job_title)
        if field_choices["Company"].get(): items.append(company)
        if field_choices["Date of Birth"].get(): items.append(f"DOB: {dob}")
        if field_choices["Blood type"].get(): items.append(f"Blood: {blood_type}")
        if field_choices["Nation"].get(): items.append(nationality)

        details_text = "  │  ".join(items) if items else "No fields selected"
        log_box.insert("end", f" {details_text} \n", (row_tag,))

    log_box.tag_raise("sel")
    log_box.bind("<Button-1>", lambda e: log_box.focus_set())

    def copy_selection(event=None):
        if log_box.tag_ranges("sel"):
            window.clipboard_clear()
            window.clipboard_append(log_box.get("sel.first", "sel.last"))
        return "break"

    log_box.bind("<Control-c>", copy_selection)
    log_box.bind("<Control-C>", copy_selection)
    
    log_box.config(state="disabled")

def show_fake_data():
    clear_window()
    apply_hk_gradient(window)
    window.configure(bg=THEME["bg_main"])

    top_bar = tk.Frame(window, bg="#07090E")
    top_bar.pack(fill="x", padx=15, pady=(12, 0))

    back_btn = create_rounded_button(top_bar, "Back to Menu", show_dashboard, THEME["bg_card"], THEME["text_body"], THEME["soul_bg"], width=110, height=28, radius=14, border_color=THEME["border"])
    back_btn.pack(side="left")

    logout_button = create_rounded_button(top_bar, "Logout", show_login, THEME["crimson_bg"], THEME["crimson_fg"], THEME["crimson_hover"], width=80, height=28, radius=14, border_color=THEME["crimson_fg"])
    logout_button.pack(side="right")
    
    dashboard_title = tk.Label(window, text="✦ FAKE DATA GENERATOR ✦", font=("Georgia", 15, "bold"), bg="#07090E", fg=THEME["text_title"])
    dashboard_title.pack(pady=(5, 5))

    session_counter = tk.IntVar(value=0)

    count_label = tk.Label(window, text="Profiles Generated This Session: 0", font=("Georgia", 10, "bold"), bg="#07090E", fg=THEME["soul_accent"])
    count_label.pack(pady=(0, 10))

    field_panel = tk.Frame(window, bg=THEME["bg_card"], highlightbackground=THEME["border"], highlightthickness=1, padx=14, pady=8)
    field_panel.pack(pady=(4, 8))

    select_header = tk.Frame(field_panel, bg=THEME["bg_card"])
    select_header.pack(pady=(0, 6))
    tk.Label(select_header, text="Select Fields to Include:", font=("Georgia", 9, "bold"), bg=THEME["bg_card"], fg=THEME["text_muted"]).pack(side="left", padx=(0, 10))
    create_rounded_button(select_header, "Select All", lambda: [v.set(True) for v in field_choices.values()], THEME["soul_bg"], THEME["soul_accent"], THEME["soul_hover"], width=82, height=24, border_color=THEME["soul_accent"]).pack(side="left", padx=4)
    create_rounded_button(select_header, "Clear All", lambda: [v.set(False) for v in field_choices.values()], THEME["bg_input"], THEME["text_body"], THEME["soul_bg"], width=78, height=24, border_color=THEME["border"]).pack(side="left", padx=4)

    checkbox_frame = tk.Frame(field_panel, bg=THEME["bg_card"])
    checkbox_frame.pack()

    field_choices = {}
    field_choices["Name"] = tk.BooleanVar(value=False)
    field_choices["Email"] = tk.BooleanVar(value=False)
    field_choices["Phone"] = tk.BooleanVar(value=False)
    field_choices["Dates"] = tk.BooleanVar(value=False)
    field_choices["Address"] = tk.BooleanVar(value=False)
    field_choices["Job"] = tk.BooleanVar(value=False)
    field_choices["Company"] = tk.BooleanVar(value=False)
    field_choices["Date of Birth"] = tk.BooleanVar(value=False)
    field_choices["Blood type"] = tk.BooleanVar(value=False)
    field_choices["Nation"] = tk.BooleanVar(value=False)

    cb_style = {
        "bg": THEME["bg_card"],
        "fg": THEME["text_body"],
        "selectcolor": THEME["bg_input"],
        "activebackground": THEME["bg_card"],
        "activeforeground": THEME["soul_accent"],
        "bd": 0,
        "highlightthickness": 0,
    }

    row1_frame = tk.Frame(checkbox_frame, bg=THEME["bg_card"])
    row1_frame.pack(side="top", fill="x", pady=2)
    tk.Checkbutton(row1_frame, text="Name", variable=field_choices["Name"], **cb_style).pack(side="left", padx=5)
    tk.Checkbutton(row1_frame, text="Email", variable=field_choices["Email"], **cb_style).pack(side="left", padx=5)
    tk.Checkbutton(row1_frame, text="Phone", variable=field_choices["Phone"], **cb_style).pack(side="left", padx=5)
    tk.Checkbutton(row1_frame, text="Dates", variable=field_choices["Dates"], **cb_style).pack(side="left", padx=5)
    tk.Checkbutton(row1_frame, text="Address", variable=field_choices["Address"], **cb_style).pack(side="left", padx=5)

    row2_frame = tk.Frame(checkbox_frame, bg=THEME["bg_card"])
    row2_frame.pack(side="top", fill="x", pady=2)
    tk.Checkbutton(row2_frame, text="Job", variable=field_choices["Job"], **cb_style).pack(side="left", padx=5)
    tk.Checkbutton(row2_frame, text="Company", variable=field_choices["Company"], **cb_style).pack(side="left", padx=5)
    tk.Checkbutton(row2_frame, text="Date of Birth", variable=field_choices["Date of Birth"], **cb_style).pack(side="left", padx=5)
    tk.Checkbutton(row2_frame, text="Blood type", variable=field_choices["Blood type"], **cb_style).pack(side="left", padx=5)
    tk.Checkbutton(row2_frame, text="Nation", variable=field_choices["Nation"], **cb_style).pack(side="left", padx=5)

    card_container = tk.Frame(window, bg=THEME["bg_card"], width=450, height=370, highlightbackground=THEME["border"], highlightthickness=2)
    card_container.pack(pady=10)
    card_container.pack_propagate(False)

    generate_btn = create_rounded_button(window, "Generate Fresh Profile Info", lambda: generate_and_update(card_container, field_choices, session_counter, count_label), THEME["soul_bg"], THEME["soul_accent"], THEME["soul_hover"], width=250, height=38, radius=18, border_color=THEME["soul_accent"])
    generate_btn.pack(pady=(8, 6))

    view_log_btn = create_rounded_button(window, "View Saved Records Log", lambda: show_records_log(card_container, field_choices), THEME["bg_card"], THEME["text_body"], THEME["soul_bg"], width=250, height=36, radius=18, border_color=THEME["border"])
    view_log_btn.pack(pady=(0, 10))

#DASHBOARD FUNCTIONS
def show_dashboard():
    clear_window()
    apply_hk_gradient(window)
    window.configure(bg=THEME["bg_main"])

    top_bar = tk.Frame(window, bg="#07090E")
    top_bar.pack(fill="x", padx=15, pady=(12, 0))

    logout_button = create_rounded_button(top_bar, "Logout", show_login, THEME["crimson_bg"], THEME["crimson_fg"], THEME["crimson_hover"], width=85, height=28, border_color=THEME["crimson_fg"])
    logout_button.pack(side="right")

    login_frame = tk.Frame(window, bg=THEME["bg_card"], padx=40, pady=35, highlightbackground=THEME["border"], highlightthickness=2)
    login_frame.pack(expand=True)

    title_heading = tk.Label(login_frame, text="✦ UTILITIES SANCTUM ✦", font=("Georgia", 15, "bold"), bg=THEME["bg_card"], fg=THEME["text_title"])
    title_heading.pack(pady=(0, 20))

    create_hk_divider(login_frame, THEME["bg_card"]).pack(pady=(0, 15))

    url_btn = create_rounded_button(login_frame, "URL Shortener", show_url_shortener, THEME["soul_bg"], THEME["soul_accent"], THEME["soul_hover"], border_color=THEME["soul_accent"])
    url_btn.pack(pady=(0, 12))

    sms_btn = create_rounded_button(login_frame, "SMS & EMAIL", show_sms_email, THEME["soul_bg"], THEME["soul_accent"], THEME["soul_hover"], border_color=THEME["soul_accent"])
    sms_btn.pack(pady=(0, 12))

    fake_btn = create_rounded_button(login_frame, "Fake Data Generator", show_fake_data, THEME["soul_bg"], THEME["soul_accent"], THEME["soul_hover"], border_color=THEME["soul_accent"])
    fake_btn.pack(pady=(0, 12))

def login_clicked():
    username_text = username_input.get()
    password_text = password_input.get()

    if username_text == "" or password_text == "":
        print("Validation Error: One or both fields are completely blank!")
        show_hk_popup("Input Error", "Please enter both a username and a password", "warning")
    else: 
        if database.check_user_credentials(username_text, password_text):
            show_hk_popup("Success", "Login successful! Welcome back.", "info")
            show_dashboard()
        else:
            show_hk_popup("Error", "Invalid username or password.", "error")
        
def register_clicked():
    username_text = username_input.get()
    password_text = password_input.get()
    
    if username_text == "" or password_text == "":
        print("Registration Error: Cannot create account with empty fields!")
        show_hk_popup("Input Error", "Cannot create account with empty fields", "warning")
    else: 
        is_created = database.create_account(username_text, password_text)
        if is_created:
            print(f"Interface Log: Sent Registration request for '{username_text}'.")
            show_hk_popup("Success", "Account created successfully!", "info")
        else:
            show_hk_popup("Registration Error", "This username is already registered!", "error")

window = tk.Tk()
window.title("Utilities")
window.geometry("680x720")

def show_login():
    clear_window()
    apply_hk_gradient(window)
    window.configure(bg=THEME["bg_main"])
    global username_input, password_input

    login_frame = tk.Frame(window, bg=THEME["bg_card"], padx=40, pady=35, highlightbackground=THEME["border"], highlightthickness=2)
    login_frame.pack(expand=True)

    title_heading = tk.Label(login_frame, text="✦ ACCOUNT AUTHENTICATOR ✦", font=("Georgia", 15, "bold"), bg=THEME["bg_card"], fg=THEME["text_title"])
    title_heading.pack(pady=(0, 20))

    create_hk_divider(login_frame, THEME["bg_card"]).pack(pady=(0, 15))

    username_label = tk.Label(login_frame, text="Username:", font=("Georgia", 9, "bold"), bg=THEME["bg_card"], fg=THEME["text_muted"])
    username_label.pack(anchor="w", pady=(5, 2))

    username_input = tk.Entry(login_frame, font=("Georgia", 11), width=26, relief="flat", bg=THEME["bg_input"], fg=THEME["text_title"], insertbackground=THEME["soul_accent"], highlightbackground=THEME["border"])
    username_input.pack(ipady=5, pady=(0, 12))

    password_label = tk.Label(login_frame, text="Password:", font=("Georgia", 9, "bold"), bg=THEME["bg_card"], fg=THEME["text_muted"])
    password_label.pack(anchor="w", pady=(5, 2))

    password_input = tk.Entry(login_frame, show="*", font=("Georgia", 11), width=26, relief="flat", bg=THEME["bg_input"], fg=THEME["text_title"], insertbackground=THEME["soul_accent"], highlightbackground=THEME["border"])
    password_input.pack(ipady=5, pady=(0, 20))

    login_button = create_rounded_button(login_frame, "Login", login_clicked, THEME["soul_bg"], THEME["soul_accent"], THEME["soul_hover"], border_color=THEME["soul_accent"])
    login_button.pack(pady=(0, 10))

    register_button = create_rounded_button(login_frame, "Create New Account", register_clicked, THEME["bg_input"], THEME["text_body"], THEME["soul_bg"], border_color=THEME["border"])
    register_button.pack()


#HOLLOWKNIGHT THEME BUTTONS
def create_rounded_button(parent, text, command, bg_color, fg_color, hover_color, width=230, height=38, radius=16, border_color=""):
    canvas = tk.Canvas(parent, width=width, height=height, bg=parent["bg"], highlightthickness=0, cursor="hand2")
    
    #Sharp chamfered Hallownest stone plaque
    cut = 6
    points = [
        cut, 1,
        width - cut, 1,
        width - 1, cut,
        width - 1, height - cut,
        width - cut, height - 1,
        cut, height - 1,
        1, height - cut,
        1, cut
    ]
    outline_col = border_color if border_color else THEME["border"]
    shape = canvas.create_polygon(points, smooth=False, fill=bg_color, outline=outline_col, width=1.5)
    
    #Subtle inner engraved frame + side diamonds on wider buttons
    if width >= 140:
        canvas.create_rectangle(6, 5, width - 6, height - 5, outline=outline_col, width=0.5)
        canvas.create_text(16, height / 2, text="◈", fill=fg_color, font=("Georgia", 8))
        canvas.create_text(width - 16, height / 2, text="◈", fill=fg_color, font=("Georgia", 8))

    label = canvas.create_text(width / 2, height / 2, text=text, fill=fg_color, font=("Georgia", 10, "bold"))

    def on_enter(e):
        canvas.itemconfig(shape, fill=hover_color, outline=THEME["text_title"])
        canvas.itemconfig(label, fill=THEME["text_title"])

    def on_leave(e):
        canvas.itemconfig(shape, fill=bg_color, outline=outline_col)
        canvas.itemconfig(label, fill=fg_color)

    canvas.bind("<Button-1>", lambda e: command())
    canvas.bind("<Enter>", on_enter)
    canvas.bind("<Leave>", on_leave)
    return canvas

def select_all_text(event):
    widget = event.widget
    if isinstance(widget, tk.Entry):
        widget.selection_range(0, "end")
        widget.icursor("end")
        return "break"
    elif isinstance(widget, tk.Text):
        widget.tag_add("sel", "1.0", "end-1c")
        widget.mark_set("insert", "end-1c")
        return "break"

window.bind_class("Entry", "<Control-a>", select_all_text)
window.bind_class("Entry", "<Control-A>", select_all_text)
window.bind_class("Text", "<Control-a>", select_all_text)
window.bind_class("Text", "<Control-A>", select_all_text)

show_login()
window.mainloop()
