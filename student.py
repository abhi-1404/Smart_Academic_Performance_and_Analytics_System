from data_handler import save_data

def add_student(students):
    sid = input("Enter Student ID: ")
    name = input("Enter Name: ")

    if sid in students:
        print("Student already exists!")
        return

    students[sid] = {
        "name": name,
        "marks": {},
        "attendance": []
    }

    save_data(students)
    print("Student saved!\n")