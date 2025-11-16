#Write a program to select a ride according to your preference.
#  The ride is divided into two major categories: 1. Bike 2. Car 
# And further, bikes and cars are divided into 2 subcategories. 
# To give the user better selection options.
vehicle=input("Do you want a car or a bike.")
if vehicle=="bike":
    bike_type=input("Do you want a geared bike(g) or a scooter(s)?")
    if bike_type=="g":
        print("You should use a model 5 bike")
    if bike_type=="s":
        print("You should use a model 33 scooter.")
else:
    car_type=input("Do you want a big car(b) or a small car(c).")
    if car_type=="b":
        print("You should get an SUV")
    else:
        print("You should get a SVDAN")