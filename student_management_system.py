print("==============================================================================")
print("==============================================================================")
print("___________________STUDENT MANAGEMENT SYSTEM__________________________________")
students = []
while True:
    print("                          MENU                                            ")
    print("                 1. Add  Student")
    print("                 2. View Student")
    print("                 3. Search Student")
    print("                 4. Update Student")
    print("                 5. Delete Student")
    print("                 6. Exit")

    choice = int(input("What is in your Mind (choice any one): "))

    if choice == 1:
        print("Add Student Selected")
        name = input("Enter Name: ")
        age = int(input("Enter Age of student: "))
        branch = input("Branch Name: ")
        student = {
            "name": name,
            "age" : age,
            "branch": branch
        }
        students.append(student)
        print("✅ Student added successfully!")
    elif choice == 2:
        print("===== STUDENT LIST =====")
        
        if len(students) == 0:
            print("No student found")
        else:
            for student in students:
                print("------------------------------------------------------")
                print(student["name"])
                print(student["age"])
                print(student["branch"])
            print("---------------------------------------------------------")
    elif choice == 3:
        print("Search Student Selected")
        search_name = input("Enter student name which you are searching: ")
        found = False
        for student in students:
            if student["name"] == search_name:
                found = True
                print("Student found !")
                print("Name:",student["name"])
                print("age:",student["age"])
                print("branch:",student["branch"])

        if not found:
                    print("Student not found")

    elif choice == 4:
        print("Update Student Selected")
        update_name = input("Enter student name to update: ")
        found = False
        for student in students:
             if student["name"] == update_name:
                  found = True
                  new_age = int(input("Enter new age: "))
                  student["age"] = new_age
                  branch_update = input("Enter you Updating Branch: ")
                  student["branch"] = branch_update
                  print("✅ Student updated successfully!")
        if not found:
                  print("Student not found")
                
    elif choice == 5:
        print("Delete Student Selected")
        search_name = input("Enter student which you want to delete: ")
        found = False
        for student in students:
             if student["name"] == search_name:
                  found = True
                  students.remove(student)
        if not found:
             print("Student is not availble")
    elif choice == 6:
        print("Thank you !")
        break
    else:
        print("Invalid choice ")
print("==============================================================================")
print("==============================================================================")