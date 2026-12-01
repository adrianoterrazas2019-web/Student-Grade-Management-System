def assign_grade (student, course, grade):

    if grade.is_valid_grade() and grade.student_id == student.student_id and grade.course_id == course.course_id:
        student.update_grade(course.course_name, grade.grade)
    else:
        print("Validation failed")

def display_menu():
    print("STUDENT MANAGEMENT SYSTEM")
    print("1. Add Student")
    print("2. Add Teacher")
    print("3. Add Course")
    print("4. Assign grade")
    print("5. Display Student Information")
    print("6. Calculate Student Average")
    print("7. Calculate Course Average")
    print("8. EXIT")

def get_user_choice():
    choice = input("Enter your choice: ")
    return choice