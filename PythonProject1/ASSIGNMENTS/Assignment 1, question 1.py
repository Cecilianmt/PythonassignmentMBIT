class Vehicle:
    def can_move(self):
        print("vehicle can move")

class Car(Vehicle):
    def can_move(self):
        print("car can move 80 km/hr")


class Bike(Vehicle):
    def can_move(self):
        print("bike can move 10km/hr")


