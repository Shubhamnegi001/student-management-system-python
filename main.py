# ---------------------------------------
# Student Management System
# ---------------------------------------

student_data = {}

# ---------- Add Student ----------
def add_student():
    try:
        roll = int(input("Enter Roll Number: "))
        if roll in student_data:
            print("Student already exists ❌")
            return

        name = input("Enter Name: ").upper()
        marks = float(input("Enter Marks: "))

        student_data[roll] = {"Name": name, "Marks": marks}
        print("Student Added Successfully ✅")

    except ValueError:
        print("Invalid Input ❌")


#------------



def view_students():
    if not student_data:
        print("No Records Found ❌")
        return

    print("\nSTUDENT RECORDS")
    print("-" * 40)
    print(f"{'Roll':<10}{'Name':<15}{'Marks':<10}")
    print("-" * 40)

    for roll, info in student_data.items():
        print(f"{roll:<10}{info['Name']:<15}{info['Marks']:<10}")

    print("-" * 40)


# ---------- Search Student ----------
def search_student():
    roll = int(input("Enter Roll Number: "))
    if roll in student_data:
        print("Student Found ✅")
        print("Name :", student_data[roll]["Name"])
        print("Marks:", student_data[roll]["Marks"])
    else:
        print("Student Not Found ❌")


# ---------- Update Marks ----------
def update_marks():
    roll = int(input("Enter Roll Number: "))
    if roll in student_data:
        new_marks = float(input("Enter New Marks: "))
        student_data[roll]["Marks"] = new_marks
        print("Marks Updated ✅")
    else:
        print("Student Not Found ❌")


# ---------- Delete Student ----------
def delete_student():
    roll = int(input("Enter Roll Number: "))
    if roll in student_data:
        del student_data[roll]
        print("Student Deleted ✅")
    else:
        print("Student Not Found ❌")


# ---------- Average Marks ----------
def average_marks():
    if not student_data:
        print("No Records ❌")
        return

    avg = sum(map(lambda x: x["Marks"], student_data.values())) / len(student_data)
    print("Average Marks:", round(avg, 2))


# ---------- Highest Marks ----------
def highest_marks():
    if not student_data:
        print("No Records ❌")
        return

    topper = max(student_data.items(), key=lambda x: x[1]["Marks"])
    print("\nTopper Student 🏆")
    print("Roll :", topper[0])
    print("Name :", topper[1]["Name"])
    print("Marks:", topper[1]["Marks"])


# ---------- Save To File ----------
def save_to_file():
    file = open("students.txt", "w")
    for roll, info in student_data.items():
        file.write(f"{roll},{info['Name']},{info['Marks']}\n")
    file.close()
    print("Data Saved to students.txt ✅")


# ---------- Menu ----------
while True:
    print("\n====== STUDENT MANAGEMENT SYSTEM ======")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Average Marks")
    print("7. Highest Marks")
    print("8. Save Records")
    print("9. Exit")

    choice = input("Enter choice (1-9): ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        search_student()
    elif choice == "4":
        update_marks()
    elif choice == "5":
        delete_student()
    elif choice == "6":
        average_marks()
    elif choice == "7":
        highest_marks()
    elif choice == "8":
        save_to_file()
    elif choice == "9":
        print("Thank You 🙏 Exiting...")
        break
    else:
        print("Invalid Choice ❌")