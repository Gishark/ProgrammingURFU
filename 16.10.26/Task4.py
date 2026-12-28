class SpaceShip:
    def __init__(self, fuel, hull, speed):
        self.fuel = fuel
        self.hull = hull
        self.speed = speed

    def fly(self):
        if self.fuel >= 10 and self.hull > 0:
            self.fuel -= 10
            self.speed += 100
        else:
            print("Полёт невозможен")

    def status(self):
        print(f"Топливо: {self.fuel}, корпус: {self.hull}, скорость: {self.speed}")


class CrewMember:
    def __init__(self, name, health, skill, role):
        self.name = name
        self.health = health
        self.skill = skill
        self.role = role

    def rest(self):
        self.health = min(100, self.health + 10)

    def status(self):
        print(f"{self.role} {self.name}: навык - {self.skill}, здоровье: {self.health}")


class Mission:
    def __init__(self, goal, resources):
        self.goal = goal
        self.resources = resources

    def event(self, ship, member, event_name):
        print("Событие:", event_name)
        if event_name == "Астероид":
            ship.hull = max(0, ship.hull - 20)
        elif event_name == "Авария":
            ship.speed = 0
            member.health = max(0, member.health - 10)

    def refuel(self, ship):
        if self.resources >= 10:
            ship.fuel += 10
            self.resources -= 10


ship = SpaceShip(100, 100, 0)
pilot = CrewMember("Иван", 100, "Управление", "Пилот")
mission = Mission("Долететь до Марса", 50)

print("Цель:", mission.goal)
pilot.status()

ship.fly()
ship.status()

mission.event(ship, pilot, "Астероид")
ship.status()

mission.event(ship, pilot, "Авария")
ship.status()
pilot.status()

pilot.rest()
pilot.status()

mission.refuel(ship)
ship.status()
print("Ресурсы:", mission.resources)
