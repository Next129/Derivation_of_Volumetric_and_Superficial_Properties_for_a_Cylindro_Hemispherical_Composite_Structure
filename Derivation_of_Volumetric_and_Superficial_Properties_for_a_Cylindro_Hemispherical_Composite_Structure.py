import math as mm

radius = input("Enter the radius of the capsule (in meters): ")
height = input("Enter the height of the middle cylinder (in meters): ")

radius = float(radius)
height = float(height)


volume = mm.pi * radius**2 * (((4/3)*radius) + height)
surfacearea = 2 * mm.pi * radius * ((2*radius) + height) 


print("The volume of the capsule is %.4f cubic meters" % volume)
print("The surface area of the capsule is %.4f square meters" % surfacearea)