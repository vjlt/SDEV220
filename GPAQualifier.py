"""
Vince Tarnecy
GPAQualifier.py
https://github.com/vjlt/SDEV220

This program takes a student's last name and first name from input, as well as their GPA.
The program will then output a result based on the GPA, either Dean's List, Honor Roll, or neither.
After outputting the result, it will loop back to the beginning.
If "ZZZ" is input for the last name, the program will exit.
"""

while True:
    last_name = input("Enter your last name: ")
    if last_name == 'ZZZ':
        print("Exiting")
        break
    first_name = input("Enter your first name: ")
    gpa = float(input("Enter your GPA: "))
    if gpa >= 3.5:
        print(f"{first_name} {last_name} made the Dean's List!")
    elif gpa >= 3.25:
        print(f"{first_name} {last_name} made the Honor Roll!")
    else:
        print(f"{first_name} {last_name} did not not qualify for Dean's List or Honor Roll.")