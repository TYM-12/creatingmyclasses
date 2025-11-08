class Car:
    def __init__(self, make, model, year, speed):
        self.make = make
        self.model = model
        self.year = year
        self.speed = speed
    def accelerate(self, speed):
        self.speed += speed
        print(f"The {self.make} {self.model} is now going {self.speed} km/h.")
    def brake(self, speed):
        self.speed -= speed
        if self.speed < 0:
            self.speed = 0
        print(f"The {self.make} {self.model} is now going {self.speed} km/h.")
Car_1 = Car(make="Thrust", model="SSC", year=1997, speed=1227.985)
print(Car_1.make, Car_1.model, Car_1.year, Car_1.speed)
Car_1.accelerate(10)