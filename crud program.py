student = []
while True:
    print("\n==student management==")
    print("1. create")
    print("2. read")
    print("3. update")
    print("4. search")
    print("5. delete")
    print("6. exit")



    choice = input("Enter your choice: ")
    if choice == "1":
        id = input("enter your id num.")
        if any(s["id"] == id for s in student):
            print("id already exits")

        else:
            name = input("enter student name: ")
            student.append({"id" : id,"name" : name})
            print("Student created successfully")



    elif choice == "2":
        if not student:
            print("No student found")
        else:
            for s in student:
                print("id:", s["id"], "Name:", s["name"])



    elif choice == "3":
        id = input("enter your id num.: ")
        for s in student:
            if s["id"] == id:
                s["name"] = input("enter new student name: ")
                print("Student updated successfully")
                break
        else:
            print("Student not found")



    elif choice == "4":
        id = input("enter your id num.: ")
        for s in student:
            if s["id"] == id:
                print("id:", s["id"], "Name:", s["name"])
                break
        else:
            print("Student not found")



    elif choice == "5":
        id = input("enter your id num.: ")
        for s in student:
            if s["id"] == id:
                student.remove(s)
                print("Student deleted successfully")
                break
        else:
            print("Student not found")



    elif choice == "6":
        print("Exiting program")
        break

    else:
        print("Invalid choice")


