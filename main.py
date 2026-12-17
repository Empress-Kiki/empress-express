from models import Booking, Customer
from storage import BOOKINGS_FILE, USERS_FILE, load_bookings, load_users, save_all


def ask(prompt):
    return input(prompt).strip().replace("|", "")


def ask_number(prompt):
    raw = input(prompt).strip()
    return int(raw) if raw.isdigit() else -1


def find_user(users, username):
    for user in users:
        if user.username.lower() == username.lower():
            return user
    return None


def find_booking(bookings, booking_id):
    for booking in bookings:
        if booking.booking_id == str(booking_id):
            return booking
    return None


def has_overlapping_trip(bookings, driver_username, date, time):
    for booking in bookings:
        if (
            booking.driver_username == driver_username
            and booking.status == "assigned"
            and booking.date == date
            and booking.time == time
        ):
            return True
    return False


def register_customer(users):
    print("\n--- Customer Registration ---")
    username = ask("Choose a username: ")
    if not username:
        print("Error: Username cannot be blank.")
        return
    if find_user(users, username) is not None:
        print("Error: Username already exists.")
        return

    password = ask("Choose a password: ")
    name = ask("Full name: ")
    address = ask("Address: ")
    phone = ask("Phone number: ")
    email = ask("Email address: ")

    if not all([password, name, address, phone, email]):
        print("Error: All registration fields are required.")
        return

    new_customer = Customer(username, password, name, address, phone, email)
    users.append(new_customer)
    save_all(USERS_FILE, users)
    print(f"Registration successful! Welcome, {name}.")


def login(users):
    print("\n--- Empress Express Login ---")
    username = ask("Username: ")
    password = ask("Password: ")
    user = find_user(users, username)
    if user and user.check_password(password):
        print(f"Login successful! Welcome back, {user.name} ({user.role}).")
        return user
    print("Invalid username or password.")
    return None


def book_taxi(customer, bookings):
    print("\n--- Book a Taxi ---")
    pickup = ask("Pickup location: ")
    dropoff = ask("Drop-off location: ")
    date = ask("Pickup date (YYYY-MM-DD): ")
    time = ask("Pickup time (HH:MM): ")

    if not all([pickup, dropoff, date, time]):
        print("Error: All booking details are required.")
        return
    if pickup.lower() == dropoff.lower():
        print("Error: Pickup and drop-off locations cannot be the same.")
        return

    booking_id = str(len(bookings) + 1)
    new_booking = Booking(booking_id, customer.username, pickup, dropoff, date, time)
    bookings.append(new_booking)
    save_all(BOOKINGS_FILE, bookings)
    print(f"Taxi booked! Your Booking ID is {booking_id} (Status: pending).")


def show_customer_bookings(customer, bookings):
    print("\n--- My Bookings ---")
    my_trips = [b for b in bookings if b.customer_username == customer.username]
    if not my_trips:
        print("You have no bookings yet.")
        return
    for b in my_trips:
        b.show()


def cancel_booking(customer, bookings):
    show_customer_bookings(customer, bookings)
    booking_id = ask_number("Enter Booking ID to cancel: ")
    if booking_id == -1:
        print("Invalid Booking ID.")
        return

    booking = find_booking(bookings, booking_id)
    if booking is None or booking.customer_username != customer.username:
        print("Booking not found under your account.")
        return
    if booking.status == "cancelled":
        print("This booking is already cancelled.")
        return

    booking.status = "cancelled"
    save_all(BOOKINGS_FILE, bookings)
    print(f"Booking {booking.booking_id} has been cancelled.")


def customer_menu(customer, bookings):
    while True:
        print("\n=== Customer Menu ===")
        print("1. Book a Taxi")
        print("2. View My Bookings")
        print("3. Cancel a Booking")
        print("4. Logout")
        choice = ask_number("Select an option: ")

        if choice == 1:
            book_taxi(customer, bookings)
        elif choice == 2:
            show_customer_bookings(customer, bookings)
        elif choice == 3:
            cancel_booking(customer, bookings)
        elif choice == 4:
            print("Logging out...")
            break
        else:
            print("Invalid option. Please try again.")


def show_driver_trips(driver, bookings):
    print("\n--- Assigned Trips ---")
    assigned = [
        b
        for b in bookings
        if b.driver_username == driver.username and b.status == "assigned"
    ]
    if not assigned:
        print("No active trips assigned to you.")
        return
    for b in assigned:
        b.show()


def driver_menu(driver, bookings):
    while True:
        print("\n=== Driver Menu ===")
        print("1. View Assigned Trips")
        print("2. Logout")
        choice = ask_number("Select an option: ")

        if choice == 1:
            show_driver_trips(driver, bookings)
        elif choice == 2:
            print("Logging out...")
            break
        else:
            print("Invalid option. Please try again.")


def show_all_bookings(bookings):
    print("\n--- All System Bookings ---")
    if not bookings:
        print("No bookings found in the system.")
        return
    for b in bookings:
        b.show()


def assign_driver(users, bookings):
    show_all_bookings(bookings)
    if not bookings:
        return

    booking_id = ask_number("Enter Booking ID to assign: ")
    if booking_id == -1:
        print("Invalid Booking ID.")
        return

    booking = find_booking(bookings, booking_id)
    if booking is None or booking.status == "cancelled":
        print("Booking not found or already cancelled.")
        return

    driver_username = ask("Enter Driver username: ")
    driver = find_user(users, driver_username)
    if driver is None or driver.role != "driver":
        print("Invalid driver username.")
        return

    if has_overlapping_trip(bookings, driver.username, booking.date, booking.time):
        print(
            f"CONFLICT ERROR: Driver '{driver.username}' already has an assigned trip "
            f"on {booking.date} at {booking.time}."
        )
        return

    booking.driver_username = driver.username
    booking.status = "assigned"
    save_all(BOOKINGS_FILE, bookings)
    print(f"Driver '{driver.username}' assigned successfully to Booking {booking.booking_id}.")


def admin_menu(users, bookings):
    while True:
        print("\n=== Administrator Menu ===")
        print("1. View All Bookings")
        print("2. Assign Driver to Booking")
        print("3. Logout")
        choice = ask_number("Select an option: ")

        if choice == 1:
            show_all_bookings(bookings)
        elif choice == 2:
            assign_driver(users, bookings)
        elif choice == 3:
            print("Logging out...")
            break
        else:
            print("Invalid option. Please try again.")


def run():
    users = load_users()
    bookings = load_bookings()

    while True:
        print("\n========================================")
        print("   EMPRESS EXPRESS TAXI BOOKING SYSTEM  ")
        print("========================================")
        print("1. Login")
        print("2. Register as Customer")
        print("3. Exit")
        choice = ask_number("Choose an option: ")

        if choice == 1:
            user = login(users)
            if user:
                if user.role == "customer":
                    customer_menu(user, bookings)
                elif user.role == "driver":
                    driver_menu(user, bookings)
                elif user.role == "admin":
                    admin_menu(users, bookings)
        elif choice == 2:
            register_customer(users)
        elif choice == 3:
            print("Thank you for using Empress Express. Goodbye!")
            break
        else:
            print("Invalid option. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    run()
