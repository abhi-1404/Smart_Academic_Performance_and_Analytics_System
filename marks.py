from data_handler import save_data

def add_marks(students):
    sid = input("Enter Student ID: ")

    if sid not in students:
        print("Student not found!")
        return

    subject = input("Enter Subject: ")
    marks = int(input("Enter Marks (0-100): "))

    if 0 <= marks <= 100:
        students[sid]["marks"][subject] = marks
        save_data(students)
        print("Marks saved!\n")
    else:
        print("Invalid marks!")