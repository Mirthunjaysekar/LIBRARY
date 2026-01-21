students = {}

while True:
    print("\nStudent Menu")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))
        students[name] = marks
        print("Student added")

    elif choice == "2":
        if not students:
            print("No student records")
        else:
            for name, marks in students.items():
                print(name, ":", marks)
            avg = sum(students.values()) / len(students)
            print("Average marks:", avg)

    elif choice == "3":
        name = input("Enter student name to search: ")
        if name in students:
            print(name, "marks:", students[name])
        else:
            print("Student not found")

    elif choice == "4":
        print("Exiting...")
        break

    else:
        print("Invalid choice")
