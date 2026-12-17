class User:
    def __init__(self, username, password, name, role):
        self.username = username
        self.password = password
        self.name = name
        self.role = role

    def check_password(self, password):
        return self.password == password

    def to_line(self):
        return f"{self.username}|{self.password}|{self.name}|{self.role}"

    def show(self):
        print(f"Username: {self.username} | Name: {self.name} | Role: {self.role}")


class Customer(User):
    def __init__(self, username, password, name, address, phone, email):
        super().__init__(username, password, name, "customer")
        self.address = address
        self.phone = phone
        self.email = email

    def to_line(self):
        return (
            f"{self.username}|{self.password}|{self.name}|"
            f"{self.role}|{self.address}|{self.phone}|{self.email}"
        )

    def show(self):
        print(
            f"Customer: {self.name} ({self.username}) | "
            f"Phone: {self.phone} | Email: {self.email} | Address: {self.address}"
        )


class Driver(User):
    def __init__(self, username, password, name, permit_no):
        super().__init__(username, password, name, "driver")
        self.permit_no = permit_no

    def to_line(self):
        return f"{self.username}|{self.password}|{self.name}|{self.role}|{self.permit_no}"

    def show(self):
        print(f"Driver: {self.name} ({self.username}) | Permit No: {self.permit_no}")


class Admin(User):
    def __init__(self, username, password, name):
        super().__init__(username, password, name, "admin")


class Booking:
    def __init__(
        self,
        booking_id,
        customer_username,
        pickup,
        dropoff,
        date,
        time,
        status="pending",
        driver_username="none",
    ):
        self.booking_id = str(booking_id)
        self.customer_username = customer_username
        self.pickup = pickup
        self.dropoff = dropoff
        self.date = date
        self.time = time
        self.status = status
        self.driver_username = driver_username

    def to_line(self):
        return (
            f"{self.booking_id}|{self.customer_username}|{self.pickup}|"
            f"{self.dropoff}|{self.date}|{self.time}|{self.status}|{self.driver_username}"
        )

    def show(self):
        print(
            f"ID: {self.booking_id} | Customer: {self.customer_username} | "
            f"{self.pickup} -> {self.dropoff} | {self.date} at {self.time} | "
            f"Status: {self.status} | Driver: {self.driver_username}"
        )