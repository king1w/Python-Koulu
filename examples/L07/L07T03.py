class car:
    def __init__(self, brand="", model="", price=""):
        self.brand = brand
        self.model = model
        self.price = price

    def __str__(self):
        return f"{self.brand},{self.model},\n {self.price},€"
    brand = ""
    model = ""
    price = ""

car1 = car("Skoda", "Octavia", "3000")
car2 = car("Audi", "A4", "4000")
car3 = car("Volvo", "V70", "5000")
print("Car 1: Brand:",car1.brand, "Model:",car1.model, "Price:",car1.price)
print("Car 2: Brand:",car2.brand, "Model:",car2.model, "Price:",car2.price)
print("Car 3: Brand:",car3.brand, "Model:",car3.model, "Price:",car3.price)

total_price = car1.price + car2.price + car3.price
print("Total price:",total_price, "€")
