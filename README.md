# Utilities Hub & Secure Authentication Gateway

A dark-themed, multi-module desktop utility suite built with Python and Tkinter. Styled with a custom **Hollow Knight** aesthetic, the application pairs a salted cryptographic login gateway with three persistent utility modules backed by a local relational SQLite database.

---

## Architectural Design & Four-Table Database Model

The application strictly follows the **Separation of Concerns (SoC)** design principle. All front-end GUI views and custom canvas components are decoupled from back-end database operations (`database.py`).

### 1. Relational SQLite Infrastructure (`database.py`)
Powered by an embedded SQLite engine (`project_users.db`), the backend initializes and manages four isolated tables upon startup:
* **`users` Table:** Stores account credentials (`id`, `username`, `salt`, `password_hash`).
* **`url_shortening` Table:** Archives original long URLs alongside their shortened TinyURL links (`id`, `url_long`, `url_short`).
* **`sms_email` Table:** Logs dispatched SMS and Email communications (`id`, `message_type`, `recipient`, `subject`, `body`).
* **`fake_profiles` Table:** Persists generated synthetic identity records (`id`, `name`, `email`, `phone`, `issue_date`, `expiry_date`, `address`, `job_title`, `company`, `dob`, `blood_type`, `nationality`, `serial_no`).

### 2. Password Cryptography & Security Gatekeepers
* **Salted SHA-256 Hashing:** Each new account generates a unique 16-byte cryptographically random salt via `os.urandom(16).hex()`, appends it to the raw password, encodes the payload as `utf-8`, and stores a non-reversible 64-character `hashlib.sha256()` digest.
* **SQL Injection Protection:** Every `INSERT` and `SELECT` statement uses parameterized placeholders (`?`) to isolate user input from SQL execution.

---

## Core Utility Modules

Once authenticated through the **Account Authenticator**, users enter the **Utilities Sanctum** dashboard to access three tools:

### 1. URL Shortener
* **Live API Integration & Validation:** Validates `http://` and `https://` prefixes before querying TinyURL's public endpoint via Python's built-in `urllib.request` and `urllib.parse` libraries.
* **Clipboard & Archive Support:** Includes one-click clipboard copying (`clipboard_append`), persistent SQLite logging, and an interactive **URL Archives** viewer.

### 2. SMS & Email Dispatcher
* **Dual-Mode Toggle:** Switches dynamically between **Email** and **SMS** modes with tailored input validation (checking for `@` in email recipients and numeric digits for SMS phone numbers).
* **Persistent Dispatch Logging:** Validates required fields, clears inputs upon submission, and commits every dispatched message directly to the `sms_email` SQLite table.

### 3. Selectable Fake Data Generator
* **Granular Field Filtering:** Features 10 toggleable checkboxes (`Name`, `Email`, `Phone`, `Dates`, `Address`, `Job`, `Company`, `Date of Birth`, `Blood type`, `Nation`) backed by `tk.BooleanVar()` states, plus **Select All** and **Clear All** controls.
* **Procedural Pixel Identicon:** Generates a randomized 4x4 geometric avatar matrix on-the-fly alongside forward-dated 5-year expiration timestamps.
* **Zebra-Striped Archive Ledger:** Displays saved records ordered newest-first inside a dual-axis (`X` and `Y`) scrollable viewport filtered by the currently selected checkboxes.

---

## Custom Hollow Knight UI & Cross-Platform Controls

* **Custom Canvas Rendering:** Replaces standard OS widgets with a vertical Abyss-to-Soul gradient backdrop, chamfered Hallownest stone plaque buttons with engraved `◈` ornaments, filigree diamond dividers, and custom modal popups (`show_hk_popup`).
* **Linux-Friendly Text Selection:** Includes a global `<Control-a>` class binding across `Entry` and `Text` widgets so `Ctrl+A` selects all text reliably on Linux X11/Wayland environments.

---

## Zero-Dependency Offline Portability

To run seamlessly on locked-down lab workstations without requiring `pip install` or administrative permissions:
1. **Compressed ZipImport Routing:** Inserts `'faker_lib.zip'` at the head of `sys.path` (`sys.path.insert(0, 'faker_lib.zip')`) so Python loads the `Faker` library directly from the local archive.
2. **Self-Initializing Startup:** Launching `python3 main.py` automatically creates `project_users.db` and all required tables if they do not already exist.