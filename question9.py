#Question9: Write a Python program to display the examination schedule. (extract the date from exam_st_date)
#Define a tuple called 'exam_st_date' containing the exam start date in the format (day, month, year)
exam_st_date = (11, 12, 2014)
#print the exam start date using string formatting 
#The '%i' placeholders are filled with values from the 'exam_st_date' tuple
print("The examination will start from: %i / %i / %i" % exam_st_date)
