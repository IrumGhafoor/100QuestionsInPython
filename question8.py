#Question 8: Write a python program to display the first and last colors from the following list 
#Create a list called 'color_list' containing color names 
color_list = ["Red", "Green", "White", "Black"]
#Print the first and last elements of the 'color_list' using string formatting 
#The '%s' placeholders are filled with the values of 'color_list[0]' (Red) and color_list[-1]' (Black)
print("%s %s" % (color_list[0], color_list[-1]))