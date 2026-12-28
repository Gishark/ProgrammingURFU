class Transport:
    def description(self):
        return "Транспортное средство"


class Car(Transport):
    def description(self):
        return "Автомобиль ездит по дороге"


class Plane(Transport):
    def description(self):
        return "Самолёт летает по воздуху"


class Ship(Transport):
    def description(self):
        return "Корабль плавает по воде"


for transport in [Car(), Plane(), Ship()]:
    print(transport.description())
