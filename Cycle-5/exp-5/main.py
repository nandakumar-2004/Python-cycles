from graphics import rectangle, circle
from graphics.graphics_3D import cuboid, sphere

print("Rectangle")
l = float(input("Enter length:"))
b = float(input("Enter breadth:"))

print("Area:", rectangle.area(l, b))
print("Perimeter:", rectangle.perimeter(l, b))

print("Circle")
r = float(input("Enter radius:"))

print("Area:", circle.area(r))
print("Perimeter:", circle.perimeter(r))

print("cuboid")
l = float(input("Enter length: "))
b = float(input("Enter breadth: "))
h = float(input("Enter height: "))

print("Surface Area:", cuboid.area(l, b, h))
print("Perimeter:", cuboid.perimeter(l, b, h))

print("sphere")
r = float(input("Enter radius: "))

print("Surface Area:", sphere.area(r))
print("Perimeter:", sphere.perimeter(r))