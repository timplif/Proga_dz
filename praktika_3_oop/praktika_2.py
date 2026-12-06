class Vehicle:
    def __init__(self, brand, speed):
        self.brand = brand
        self.speed = speed

    def description(self):
        return f"{self.brand} движется со скоростью {self.speed} км/ч"


class Car(Vehicle):
    def description(self):
        return f"Автомобиль {self.brand} едет по дороге со скоростью {self.speed} км/ч"


class Bicycle(Vehicle):
    def description(self):
        return f"Велосипед {self.brand} едет по велодорожке со скоростью {self.speed} км/ч"


class Airplane(Vehicle):
    def description(self):
        return f"Самолёт {self.brand} летит в небе со скоростью {self.speed} км/ч"


vehicles = [
    Car("Toyota", 120),
    Bicycle("Stels", 25),
    Airplane("Boeing", 900),
]

for v in vehicles:
    print(v.description())
