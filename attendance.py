from data_handler import save_data

def add_attendance(students):
    sid = input("Enter Student ID: ")

    if sid not in students:
        print("Student not found!")
        return

    status = input("Enter Attendance (P/A): ").upper()

    if status in ['P', 'A']:
        students[sid]["attendance"].append(status)
        save_data(students)
        print("Attendance saved!\n")
    else:
        print("Invalid input!")