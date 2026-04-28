def get_letter_grade(score):
    if score >= 95:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    else:
        return "F"


def check_pass_or_fail(grade):
    if grade >= 75:
        return "Pass"
    else:
        return "Fail"


def save_student_record(first_name, last_name, grade, letter_grade, status):
    with open('C:\\Users\\Administrator\\OneDrive\\Desktop\\edp\\grade.txt', "a") as file:
        file.write(f"Name: {first_name} {last_name}, Grade: {grade}, Letter: {letter_grade}, Status: {status}\n")



while True:
    first_name = input("Enter student's first name: ")
    last_name = input("Enter student's last name: ")
   
    grade = int(input("Enter student's grade (0-100): "))

    letter_grade = get_letter_grade(grade) 
    status = check_pass_or_fail(grade)

    print(f"\nLetter Grade: {letter_grade}")
    print(f"Status: {status}")

    save_student_record(first_name, last_name, grade, letter_grade, status)
    print("Record saved successfully!\n")

    choice = input("Do you want to add another student? (yes/no): ").lower()
    if choice != "yes":
        print("Exiting the program. Goodbye!")
        break
    