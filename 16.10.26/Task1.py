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
    def __init__(self, name, salary, hours, rate):
        super().__init__(name, salary)
        self.hours = hours
        self.rate = rate

    def calculate_salary(self):
        return self.salary + self.hours * self.rate


employee = Employee("Иван", 40000)
manager = Manager("Анна", 50000, 10000)
developer = Developer("Олег", 60000, 10, 500)

for person in [employee, manager, developer]:
    print(person.name, person.calculate_salary())
