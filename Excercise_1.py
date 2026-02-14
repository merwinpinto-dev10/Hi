# Circumference and Area of a Circle
import math as m

r = float(input("Enter the radius of the circle  : "))

cir = 2*m.pi*r
area = m.pi*r ** 2

print(f"Circumference of circle = {round(cir,2)}")
print(f"Area of circle = {round(area,2)}")

