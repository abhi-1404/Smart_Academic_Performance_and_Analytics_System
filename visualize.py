import matplotlib.pyplot as plt

def visualize(students):
    sid = input("Enter Student ID: ")

    if sid not in students:
        print("Student not found!")
        return

    data = students[sid]

    subjects = list(data["marks"].keys())
    marks = list(data["marks"].values())

    if not marks:
        print("No marks to display!")
        return

    plt.bar(subjects, marks)
    plt.title(f"{data['name']} - Subject Scores")
    plt.xlabel("Subjects")
    plt.ylabel("Marks")
    plt.show()