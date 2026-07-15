def add_student():
    answer = input("Do you want to add a student (y/n): ").strip().lower()

    while answer == "y":

        # Validate name
        while True:
            name = input("Enter name of the student: ").strip()

            if name:
                break

            print("Name cannot be empty.")

        # Validate roll number
        while True:
            roll_no = input("Enter roll no. of the student: ").strip()

            if not roll_no:
                print("Roll number cannot be empty.")
                continue

            # Check duplicate roll number
            duplicate = False

            for student in students:
                if student["Roll No."] == roll_no:
                    duplicate = True
                    break

            if duplicate:
                print("A student with this roll number already exists.")
            else:
                break

        # Validate marks
        while True:
            try:
                marks = int(input("Enter marks (0-100): "))

                if marks < 0 or marks > 100:
                    raise ValueError

                break

            except ValueError:
                print("Invalid marks! Enter an integer between 0 and 100.")
        student = {"Name": name, "Roll No.": roll_no, "Marks": marks}
        students.append(student)
        print("Student Added Successfully")
        answer = input("Add more?(y/n): ").strip().lower()
def view_students():
    if not students:
        print("There is no student present in the record")
    else:
        print("\nTotal Students: ",len(students))
        for i, student in enumerate(students, start = 1):
            print("\n---Student",i,"---")
            print("Name:",student["Name"])
            print("Roll No.:",student["Roll No."])
            print("Marks:",student["Marks"])
def search_student():
    if not students:
        print("There is no student present in the record")
    else:
        while True:
            roll_no = input("Enter Roll number of the student you want to search: ").strip()
            if not roll_no:
                print("You entered empty Roll no")
            else:
                for i in students:
                    if i["Roll No."] == roll_no:
                        print("\n---Student's Details---")
                        print("Name:",i["Name"])
                        print("Roll No.:",i["Roll No."])
                        print("Marks:",i["Marks"])
                        return
                else:
                    print("Student with this Roll no. doesn't exist")
def update_student():
    if not students:
        print("There is no student present in the record")
    else:
        while True:
            roll_no = input("Enter Roll number of the student you want to update: ").strip() 
            if not roll_no:
                print("You entered empty Roll no")
                continue
            found_student = {}
            for i in students:
                if i["Roll No."] == roll_no:
                    found_student = i
                    break
            else:
                print("Student with this roll number does not exist")
                break
            while True:
                updated_name = input("Enter updated name: ").strip()
                if updated_name:
                    break
                print("Name cannot be empty")
            while True:
                updated_roll_no = input("Enter updated Roll No.: ").strip()
                if not updated_roll_no:
                    print("Roll no. cannot be empty")
                    continue
                duplicate = False

                for student in students:
                    if student["Roll No."] == updated_roll_no:
                        if roll_no == updated_roll_no:
                            continue
                        duplicate = True
                        break

                if duplicate:
                    print("A student with this roll number already exist.")
                else:
                    break
            while True:
                try:
                    updated_marks = int(input("Enter marks (0-100): "))

                    if updated_marks < 0 or updated_marks > 100:
                        raise ValueError

                    break

                except ValueError:
                    print("Invalid marks! Enter an integer between 0 and 100.")


            found_student["Name"] = updated_name
            found_student["Roll No."] = updated_roll_no
            found_student["Marks"] = updated_marks
            print("Student updated successfully")
            return
def delete_student():
    if not students:
        print("There is no student present in the record")
    else:
        while True:
            roll_no = input("Enter Roll number of the student you want to delete: ").strip() 
            if not roll_no:
                print("You entered empty Roll no")
                continue
            for i, student in enumerate(students):
                if student["Roll No."] == roll_no:
                    del students[i]
                    print("Student deleted successfully")
                    break
            else:
                print("Student with this Roll No. doesn't exist")
            return

students = []
while True: 
    print("\n-------Student Record Manager-------")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Delete Student")
    print("6. Exit")
    try:
        choice = int(input("Enter your choice(1-6): "))
        if choice == 1:
            add_student()
        elif choice == 2:
            view_students()
        elif choice == 3:
            search_student()
        elif choice == 4:
            update_student()
        elif choice == 5:
            delete_student()
        elif choice == 6:
            print("Thanks for using Student Record Manager")
            break
        else:
            print("Invalid choice! Please enter a number between 1-6")
    except ValueError:
        print("Please enter an integer between 1 to 6")