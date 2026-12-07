marks = int(input("Enter student's marks: "))

if (marks >= 90 and marks <= 100):
    print("Grade: Outstanding")

elif (marks >= 80 and marks >=89):
    print("Grade: Excellent")

elif (marks >= 70 and marks >=79):
    print("Grade: Very Good")

elif (marks >= 60 and marks >=69):
    print("Grade: Good")

elif (marks >= 50 and marks >=59):
    print("Grade: Average")

elif (marks <=50):
    print("Grade: Needs Improvement")

else:
    print("Invalid Marks")
