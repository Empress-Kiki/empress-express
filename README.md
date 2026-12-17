# Empress Express — Taxi Booking System (Console Version)

A command-line Python taxi booking application developed for **CIS020-1 — Introduction to Software Development**. It demonstrates object-oriented design, pipe-delimited flat-file persistence, role-based console menus, and automated schedule conflict prevention.

## Features
- **Customer:** Register an account, log in, book a taxi trip (pickup, drop-off, date, and time), view personal booking history, and cancel active bookings.
- **Driver:** Log in and view trips currently assigned to them (`status: assigned`).
- **Administrator:** Log in, view all system bookings, and assign drivers to pending bookings while automatically blocking overlapping trips on the same date and time.

## Project Structure
```text
empress_express/
├── data/
│   ├── bookings.txt   # Saved booking records (|-delimited)
│   └── users.txt      # Saved user accounts (|-delimited)
├── main.py            # Console menus, input validation, and workflow rules
├── models.py          # Domain classes: User, Customer, Driver, Admin, Booking
├── storage.py         # Flat-file loading, saving, and default data setup
└── README.md          # Project overview and usage guide

## Acknowledgements & Reference Material
- Developed for **CIS020-1: Introduction to Software Development** (lecturer: Gerard Ragbir).
- Project structure and README layout were informed by course examples in the `Uba` repository (`uba-basic`), while the application logic and flat-file persistence for Empress Express were written for this assignment.
