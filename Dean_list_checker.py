"""
Author: Odunayo Olufemi
File name: Dean_list_checker.py

Description:
This Python app accepts student names and GPAs, then determines
whether each student qualifies for the Dean's List or the Honor Roll.
The program stops when the user enters "ZZZ" as the last name.
It uses conditional statements to evaluate the GPA and provide appropriate feedback.

Variables:
- lName: str - stores the last name of the student
- fName: str - stores the first name of the student
- gpa: float - stores the GPA of the student
"""






while True:
    lName = input("Enter your last name: ")
    if lName.upper() == "ZZZ":
        print("Exiting the program.")
        break
    fName = input("Enter your first name: ")

    gpa = float(input("Enter your GPA: "))
    if gpa >= 3.5:
        print(f"Congratulations {fName} {lName}, you have made the Dean's List!\n")
    elif gpa >= 3.25:
        print(f"Good job {fName} {lName}, you have made the Honor Roll!\n")
    else:
        print(f"Keep trying {fName} {lName}, you did not make the Dean's List or Honor Roll.\n")
