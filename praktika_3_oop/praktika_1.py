class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_salary(self):
        return self.salary


class Manager(Employee):
    def __init__(self, name, salary, bonus):
        super().__init__(name, salary)
        self.bonus = bonus

    def calculate_salary(self):
        return self.salary + self.bonus


class Developer(Employee):
    def __init__(self, name, salary, overtime_hours):
        super().__init__(name, salary)
        self.overtime_hours = overtime_hours

    def calculate_salary(self):
        return self.salary + self.overtime_hours * 500


worker = Employee("Иван", 50000)
manager = Manager("Ольга", 80000, 20000)
developer = Developer("Пётр", 90000, 10)

print(f"{worker.name}: {worker.calculate_salary()} руб.")
print(f"{manager.name}: {manager.calculate_salary()} руб.")
print(f"{developer.name}: {developer.calculate_salary()} руб.")
