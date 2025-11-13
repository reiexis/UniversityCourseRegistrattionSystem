def main():
    student_list = []  # Initialize student list
    course_catalog = ("Math", "English", "Physics", "Chemistry", "Biology")  # Initialize course catalog

    add_another = "yes"  # Confirm if student wants to add or drop more courses

    while add_another.lower() == "yes":  # Condition to continue updating the list
        task = input("What do you want to do today (Register/Drop): ").lower()

        if task == "register":
            name_student = input("What is your name: ")
            student_course = input("What course do you want to register: ")

            add_data = {"name": name_student, "course": student_course}
            student_list.append(add_data)

            print(f"\n {name_student} has been registered for {student_course}.")
            print(f"Your current enrollment status: {student_list}")
            print(f"Available courses: {course_catalog}")

        elif task == "drop":
            name_student = input("What is your name: ")
            student_course = input("What course do you want to drop: ")

            found = False
            for record in student_list:
                if record["name"] == name_student and record["course"] == student_course:
                    student_list.remove(record)
                    print(f"\n️ {name_student} has dropped {student_course}.")
                    found = True
                    break

            if not found:
                print(f"\n️ No matching record found for {name_student} in {student_course}.")

            print(f"Current enrollment list: {student_list}")
            print(f"Available courses: {course_catalog}")

        else:
            print("\nThese are the available courses:")
            print(course_catalog)

        add_another = input("\nDo you want to complete another task? (yes/no): ")

    print("\nFinal enrollment status:", student_list)
    print(" Thank you!")

if __name__ == "__main__":  # Call main function
    main()
