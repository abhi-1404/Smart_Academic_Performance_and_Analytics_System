import json
from data_handler import load_data
from student import add_student
from marks import add_marks
from attendance import add_attendance
from analytics import analytics
from visualize import visualize

students = load_data()

# -------- MENU --------
def menu():
    while True:
        print("\n===== SAPAS ADVANCED MENU =====")
        print("1. Add Student")
        print("2. Add Marks")
        print("3. Add Attendance")
        print("4. View Students")
        print("5. Analytics")
        print("6. Visualize")
        print("7. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_student(students)
        elif choice == '2':
            add_marks(students)
        elif choice == '3':
            add_attendance(students)
        elif choice == '4':
            print(json.dumps(students, indent=4))
        elif choice == '5':
            analytics(students)
        elif choice == '6':
            visualize(students)
        elif choice == '7':
            print("Exiting SAPAS...")
            break
        else:
            print("Invalid choice!")

menu()