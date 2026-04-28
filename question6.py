#Question 6: 150 QUESTIONS IN PYTHON SERIES

#Write a Python program that accepts a sequence of comma-separated numbers from the user and 
#generates a list and a tuple of those numbers 


#Prompt the user to input a sequence of comma-separated numbers and store it in the 'values' variable
values = input("Input some comma-separated numbers:")

#Split the 'values' string into a list using commas as separators and store it in the 'list' variable
list = values.split(",")

#convert the 'list' into a tuple and store it in the 'tuple' variable
tuple = tuple(list)

#print the list 
print("List:", list)

#print the tuple 
print("Tuple:", tuple)
