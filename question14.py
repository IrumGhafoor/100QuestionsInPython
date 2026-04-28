#Question 14: 150 Questions in Python Series

#Write a Python program to calculate the number of days between two dates 

#Import the 'date' class from the 'datetime' module
from datetime import date 

#Define a start date as April 1, 2016 
f_date = date(2016, 4, 1)

#Define an end date as April 30, 2016
l_date = date(2016, 4, 30)

#Calculate the difference between the end date and start date 
delta = l_date - f_date 
#Print the number of days in the time difference 
print(delta.days)
