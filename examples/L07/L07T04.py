import random

class Car:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price

brands = ['Audi', 'BMW', 'Ford', 'Opel', 'Skoda', 'Volvo', 'VW']

cars = []

for i in range(5):  #Tehdään 5 autoa jossa brand ja price on randomilla valittu
    brand = random.choice(brands)
    price = random.randint(1000, 10000)
    
    car = Car(brand, price)
    cars.append(car)

total_price = sum(car.price for car in cars)

for i, car in enumerate(cars, 1):
    print("Auto", i,":", "Brand:", car.brand, "Price:", car.price,"euroa")

print("Total price:",total_price, "€")