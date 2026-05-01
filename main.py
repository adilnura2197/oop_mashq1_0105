class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def move(self):
        print("Transport harakatlanmoqda")


class Car(Vehicle):
    def __init__(self, brand, speed, fuel, doors):
        super().__init__(brand, speed)
        self.fuel = fuel
        self.doors = doors

    def move(self):
        super().move()
        print(f"Brend: {self.brand}")
        print(f"Tezlik: {self.speed}")

    def show_fuel(self):
        print(f"Yoqilg‘i: {self.fuel}")


c1 = Car("BMW", 240, "Benzin", 4)

c1.move()
c1.show_fuel()
