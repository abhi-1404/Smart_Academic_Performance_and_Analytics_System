def analytics(students):
    print("\n--- Analytics ---")

    for sid, data in students.items():
        marks = list(data["marks"].values())

        if marks:
            avg = sum(marks) / len(marks)
            print(f"{data['name']} Average: {avg:.2f}")

            if avg < 40:
                print("⚠ At Risk Student")

        attendance = data["attendance"]

        if attendance:
            percent = (attendance.count('P') / len(attendance)) * 100
            print(f"Attendance: {percent:.2f}%\n")