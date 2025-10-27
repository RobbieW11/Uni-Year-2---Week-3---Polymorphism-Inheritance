
def phone_menu (option: int):
    match option:
        case 1:
            print("Calling Customer Service...")
        case 2:
            print("Accessing Account Information...")
        case 3:
            print("Connecting to Technical Support...")
        case 4:
            print("Speaking with a Sales Representative...")
        case _:
            print("Invalid option. Please try again.")

# test the function
#phone_menu(1)
#phone_menu(2)
#phone_menu(3)
#phone_menu(4)
#phone_menu(7)

class Vehicle:
    def __init__(self, make, model, license_plate, driver_id="000", mileage=0, location="", seats=4, notes=""):
        self.make = make
        self.model = model
        self.license_plate = license_plate
        self.driver_id = driver_id
        self.mileage = mileage
        self.location = location
        self.notes = notes

    def display_info(self):
        return f"{self.make} {self.model} (License: {self.license_plate})"

class Car(Vehicle):
    def __init__(self, make, model, license_plate, driver_id="000", mileage=0, location="", seats=4, notes=""):
        super().__init__(make, model, license_plate, driver_id, mileage, location, seats, notes)
        self.seats = seats

    def display_info(self):
        return f"{self.make} {self.model}, (Seats: {self.seats}, License: {self.license_plate})"

class Truck(Vehicle):
    def __init__(self, make, model, license_plate, driver_id="000", mileage=0, location="", seats=4, notes="", payload=0, bed_length=0, bed_width=0, bed_height=0):
        super().__init__(make, model, license_plate, driver_id, mileage, location, seats, notes)
        self.payload = payload
        self.bed_length = bed_length
        self.bed_width = bed_width
        self.bed_height = bed_height

    def display_info(self):
        return f"{super().display_info()}, Payload: {self.payload}kg, Bed Length: {self.bed_length}, Bed Width: {self.bed_width}, Bed Height: {self.bed_height}"

vehicles = [
    Car("Ferrari", "458", "0231LKA", "213", 941, "San Francisco", 2, "Bad Steering"),
    Car("Toyota", "Corolla", "ABC123", location="New York", mileage=10000),
    Truck("Ford", "F-150", "XYZ789", payload=1000, bed_length=6, bed_width=4, bed_height=2)
]

for vehicle in vehicles:
    print(vehicle.display_info())


class Rental_Car(Vehicle):
    def __init__(self, make, model, license_plate, driver_id="000", mileage=0, location="", seats=4, notes="", duration=21600, cost=50):
        super().__init__(make, model, license_plate, driver_id, mileage, location, seats, notes)
        self.seats = seats
        self.duration = duration
        self.cost = cost

    def display_info(self):
        return f"This Rental is a {self.make} {self.model} assigned to driver {self.driver_id}, Seats: {self.seats}, Duration: {self.duration}, at a Cost of {self.cost} per day"

class Rental_Truck(Vehicle):
    def __init__(self, make, model, license_plate, driver_id="000", mileage=0, location="", seats=4, notes="", payload=0, bed_length=0, bed_width=0, bed_height=0, duration=21600, cost=80):
        super().__init__(make, model, license_plate, driver_id, mileage, location, seats, notes)
        self.duration = duration
        self.cost = cost
        self.payload = payload
        self.bed_length = bed_length
        self.bed_width = bed_width
        self.bed_height = bed_height

    def display_info(self):
        return f"This Rental is a {self.make} {self.model} assigned to driver {self.driver_id}, Payload: {self.payload}kg, Bed Length: {self.bed_length}, Bed Width: {self.bed_width}, Bed Height: {self.bed_height}, Duration: {self.duration}, at a Cost of {self.cost} per day"

rental = [
    Rental_Car("Ferrari", "458", "0231LKA", "661", 941, "San Francisco", 2, "Bad Steering", 21600, 50),
    Rental_Truck("Ford", "F-150", "XYZ789", "551", 9039, "New York", 6, "", 1000, 6, 4, 2, 19600, 80)
]

for rental in rental:
    print(rental.display_info())