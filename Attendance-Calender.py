
students = []

while True:

    print("\n===== ATTENDANCE MANAGEMENT SYSTEM =====")
    print("1. Add Student Attendance")
    print("2. View All Attendance")
    print("3. Update Attendance")
    print("4. Generate Attendance Report")
    print("5. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        name = input("Enter Student Name: ")
        month = input("Enter Month: ")
        days = int(input("Enter Number of Days: "))

        attendance = []

        for day in range(1, days + 1):

            while True:
                status = input(
                    f"Day {day} - Present (P) / Absent (A) / Late (L): "
                ).upper()

                if status == "P":
                    attendance.append("Present")
                    break

                elif status == "A":
                    attendance.append("Absent")
                    break

                elif status == "L":
                    attendance.append("Late")
                    break

                else:
                    print("Invalid input! Enter P, A or L.")

        students.append({
            "name": name,
            "month": month,
            "attendance": attendance
        })

        print("\nAttendance Added Successfully!")

    
    elif choice == "2":

        if not students:
            print("No Student Records Found!")

        else:
            for student in students:

                print("\nStudent:", student["name"])
                print("Month:", student["month"])

                for day in range(len(student["attendance"])):
                    print(
                        f"Day {day + 1}: {student['attendance'][day]}"
                    )

    
    elif choice == "3":

        student_name = input("Enter Student Name: ")

        found = False

        for student in students:

            if student["name"].lower() == student_name.lower():

                found = True

                print("\nStudent:", student["name"])

                for day in range(len(student["attendance"])):
                    print(
                        f"Day {day + 1}: {student['attendance'][day]}"
                    )

                day = int(input("\nEnter Day Number to Update: "))

                if 1 <= day <= len(student["attendance"]):

                    while True:

                        status = input(
                            "Enter New Status (P/A/L): "
                        ).upper()

                        if status == "P":
                            student["attendance"][day - 1] = "Present"
                            break

                        elif status == "A":
                            student["attendance"][day - 1] = "Absent"
                            break

                        elif status == "L":
                            student["attendance"][day - 1] = "Late"
                            break

                        else:
                            print("Invalid input! Enter P, A or L.")

                    print("\nAttendance Updated Successfully!")

                else:
                    print("Invalid Day Number!")

                break

        if not found:
            print("Student Not Found!")

    
    elif choice == "4":

        student_name = input("Enter Student Name: ")

        found = False

        for student in students:

            if student["name"].lower() == student_name.lower():

                found = True

                attendance = student["attendance"]

                present = attendance.count("Present")
                absent = attendance.count("Absent")
                late = attendance.count("Late")

                total_days = len(attendance)

                effective_present = present + (late * 0.5)

                percentage = (effective_present / total_days) * 100

                print("\n===== ATTENDANCE REPORT =====")
                print("Student:", student["name"])
                print("Month:", student["month"])
                print("Present:", present)
                print("Absent:", absent)
                print("Late:", late)
                print("Attendance:", round(percentage, 2), "%")

                if percentage >= 75:
                    print("Status: Eligible")
                else:
                    print("Status: Short Attendance")

                break

        if not found:
            print("Student Not Found!")

    
    elif choice == "5":
        print("\nThank you for using Attendance Management System!")
        break

    else:
        print("Invalid Choice! Please try again.")
