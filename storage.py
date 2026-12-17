import os
from models import Admin, Booking, Customer, Driver

DATA_DIR = "data"
USERS_FILE = os.path.join(DATA_DIR, "users.txt")
BOOKINGS_FILE = os.path.join(DATA_DIR, "bookings.txt")


def ensure_data_files():
    os.makedirs(DATA_DIR, exist_ok=True)
    for filepath in (USERS_FILE, BOOKINGS_FILE):
        if not os.path.exists(filepath):
            with open(filepath, "w", encoding="utf-8"):
                pass


def read_lines(filepath):
    ensure_data_files()
    with open(filepath, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def write_lines(filepath, lines):
    ensure_data_files()
    with open(filepath, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")


def save_all(filepath, items):
    write_lines(filepath, [item.to_line() for item in items])


def load_users():
    lines = read_lines(USERS_FILE)
    if not lines:
        default_users = [
            Admin("admin", "admin123", "System Administrator"),
            Driver("marcus", "pass123", "Marcus Reid", "DP-1042"),
            Driver("elena", "pass123", "Elena Vance", "DP-2089"),
        ]
        save_all(USERS_FILE, default_users)
        return default_users

    users = []
    for line in lines:
        parts = line.split("|")
        role = parts[3]
        if role == "customer" and len(parts) >= 7:
            users.append(
                Customer(parts[0], parts[1], parts[2], parts[4], parts[5], parts[6])
            )
        elif role == "driver" and len(parts) >= 5:
            users.append(Driver(parts[0], parts[1], parts[2], parts[4]))
        elif role == "admin" and len(parts) >= 4:
            users.append(Admin(parts[0], parts[1], parts[2]))
    return users


def load_bookings():
    lines = read_lines(BOOKINGS_FILE)
    bookings = []
    for line in lines:
        parts = line.split("|")
        if len(parts) >= 8:
            bookings.append(
                Booking(
                    parts[0],
                    parts[1],
                    parts[2],
                    parts[3],
                    parts[4],
                    parts[5],
                    parts[6],
                    parts[7],
                )
            )
    return bookings