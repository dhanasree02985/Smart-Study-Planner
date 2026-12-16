import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("study_data.json")
try:
    with open(DATA_FILE, "r") as file:
        data = json.load(file)

    subjects = data["subjects"]
    tasks = data["tasks"]
    completed_tasks = data["completed_tasks"]

except FileNotFoundError:
    subjects = []
    tasks = []
    completed_tasks = []
def save_data():
    data = {
        "subjects": subjects,
        "tasks": tasks,
        "completed_tasks": completed_tasks
    }

    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

while True:
    print("\nWelcome to Smart Study Planner!")
    print("1. Add Subject")
    print("2. Add Study Task")
    print("3. View Subjects and Tasks")
    print("4. Mark Task Completed")
    print("5. Exit")
    print("NEW VERSION RUNNING")

    choice = input("Enter your choice: ")

    if choice == "1":
        subject = input("Enter subject name: ")
        subjects.append(subject)
        save_data()
        print("Subject added successfully!")

    elif choice == "2":
        task = input("Enter your study task: ")
        tasks.append(task)
        save_data()
        print("Task added successfully!")

    elif choice == "3":
        print("Your Subjects:")
        for subject in subjects:
            print(subject)

        print("Your Tasks:")
        for task in tasks:
            print(task)

        print("Completed Tasks:")
        for task in completed_tasks:
            print(task)

    elif choice == "4":
        print("Your Tasks:")
        for task in tasks:
            print(task)

        task = input("Enter completed task name: ")

        if task in tasks:
            tasks.remove(task)
            completed_tasks.append(task)
            save_data()
            print("Task marked as completed!")
        else:
            print("Task not found!")

    elif choice == "5":
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")