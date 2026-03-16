
class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def start(self):
        print(f"{self.brand} vehicle started")

    def stop(self):
        print(f"{self.brand} vehicle stopped")


class Car(Vehicle):
    def __init__(self, brand, speed, doors):
        super().__init__(brand, speed)
        self.doors = doors

    def car_info(self):
        print(f"Car Brand: {self.brand}, Speed: {self.speed}, Doors: {self.doors}")



class Motorcycle(Vehicle):
    def __init__(self, brand, speed, helmet_required):
        super().__init__(brand, speed)
        self.helmet_required = helmet_required

    def bike_info(self):
        print(f"Bike Brand: {self.brand}, Speed: {self.speed}, Helmet Required: {self.helmet_required}")


car1 = Car("Toyota", 180, 4)
bike1 = Motorcycle("Yamaha", 140, True)

car1.start()
car1.car_info()

bike1.start()
bike1.bike_info()
