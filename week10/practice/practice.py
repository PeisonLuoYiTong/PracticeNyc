# class Car:
#     def __init__(self, model, year, color, for_sale):
#         self.model = model
#         self.year = year
#         self.color = color
#         self.for_sale = for_sale
from car import Car

car1 = Car("Cherry Cadilac", 1977, "Ruby", True)

print(car1.model)
print(car1.year)
print(car1.color)
print(car1.for_sale)

car1.drive()
car1.stop()
car1.stats()

car2 = Car("Honda Civic", 2012, "White", False)

print(car2.model)
print(car2.year)
print(car2.color)
print(car2.for_sale)

car2.drive()
car2.stop()
car2.stats()