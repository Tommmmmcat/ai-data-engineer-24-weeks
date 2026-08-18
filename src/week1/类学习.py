class Car:

    def __init__(self,name,price,band,speed):
        self.name=name
        self.price=price
        self.band=band
        self.speed=speed

    def __str__(self):
        return f"{self.name} {self.price} {self.band} {self.speed}"

    def speed(self):
        return f"{self.speed} km/h"

    def __eq__(self, other):
        return self.name == other.name and self.price == other.price and self.band == other.band

    

car1 = Car('X5','500000','bmw','200')
car2 = Car('X5','500000','bmw','200')
print(car1)