#Question 4: 150 QUESTIONS IN PYTHON SERIES
#How to calculate area of a circle?
#import the 'pi' constant from the 'math' module to calculate the area of a circle 
from math import pi 
#prompt the user to input the radius of the circle
r = float(input("Input the radius of the circle:"))
#calculate the area of the circle using the formula: area = pi * r^2 
area = pi * r ** 2
#Display the result, including the radius and calculated area 
print("The area of the circle with radius" + str(r) + "is:" +str(area))