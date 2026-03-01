''' 
unit2_lab4_mckenna.py 

course ID: CPRG-216-A Object Orriented Programming

Student Test Scores:

This program prompts the user to input a student name and their current grade and reads a list of 
student names and their coresponding test grades and stores them in a dictionary. When the user enters 
the name 'END' to stop inputing names and grades. the program then displays in 2 columns the student 
name and the grade they acheived. The program also calculates and displays the average score and also 
displays the highest score and who acheived it.


Author: McKenna Morrison-Ripley

date: 02/28/2026

'''

student_grades = {}
count = 0
total_score= 0 
student_num = 1

print("Enter each student's name and score. When done, type END for student's name.")

#sentinel controlled while loop
student_name = input(f"{student_num}. Student Name: ")
while student_name.upper() != 'END':
    grade =float( input("   Score: "))
    student_grades[student_name] = grade
    count = count +1 
    student_num = student_num + 1
    student_name = input(f"{student_num}. Student name:")

    # calculate the average grade of the class
for grade in student_grades.values():
    total_score = total_score + grade
average_grade= total_score / count

# find highest grade 
highest_grade = None
for grade in student_grades.values():
    if highest_grade is None or grade > highest_grade:
        highest_grade = grade

#find student with highest score
top_student = []
for student_name, grade in student_grades.items():
    if grade == highest_grade:
        top_student.append(student_name)
    
#print average and top student/score
print(f"\nClass average score is {average_grade:.1f}")
print(f"Highest score of {highest_grade:.1f} achieved by {top_student[0]}!")

# Display student grades and names in 2 columns
print(f"\n{'Student Name' :<15}  {'Grade' :>5}")
print("-" * 15 + "  " + "-" * 5)

for student_name, grade in student_grades.items():
    print(f"{student_name:<16} {grade:>4.1f}")



