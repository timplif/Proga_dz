class SpaceShip:
    def __init__(self, name, fuel=100, hull=100, speed=0):
        self.name = name
        self.fuel = fuel
        self.hull = hull
        self.speed = speed

    def accelerate(self, amount):
        if self.fuel >= amount:
            self.speed += amount * 10
            self.fuel -= amount
            print(f"{self.name} разогнался до {self.speed} км/с. Топлива осталось: {self.fuel}")
        else:
            print("Не хватает топлива!")

    def take_damage(self, damage):
        self.hull -= damage
        print(f"{self.name} получил урон! Состояние корпуса: {self.hull}%")


class CrewMember:
    def __init__(self, name, role, skill, health=100):
        self.name = name
        self.role = role
        self.skill = skill
        self.health = health

    def info(self):
        return f"{self.name} — {self.role}, навык: {self.skill}/10, здоровье: {self.health}%"


class Mission:
    def __init__(self, goal, ship, crew):
        self.goal = goal
        self.ship = ship
        self.crew = crew
        self.events = []

    def asteroid_event(self):
        self.ship.take_damage(20)
        self.events.append("Столкновение с астероидом")

    def start(self):
        print(f"=== Миссия началась! Цель: {self.goal} ===")
        print("Экипаж:")
        for member in self.crew:
            print(" ", member.info())

        self.ship.accelerate(3)
        self.asteroid_event()
        self.ship.accelerate(2)

        print("=== Миссия завершена ===")
        print(f"Топливо: {self.ship.fuel}, корпус: {self.ship.hull}%, скорость: {self.ship.speed} км/с")
        print(f"События миссии: {self.events}")


ship = SpaceShip("Звезда-1")
crew = [
    CrewMember("Иван", "пилот", 9),
    CrewMember("Мария", "инженер", 8),
]

mission = Mission("Долететь до Марса", ship, crew)
mission.start()
