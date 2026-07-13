students={}
while True:
  print("\n----- STUDENT MANAGEMENT SYSTEM -----")
  print("1. Add Student")
  print("2. Display Students")
  print("3. Search Student")
  print("4. Update Marks")
  print("5. Delete Student")
  print("6. Find Topper")
  print("7. Find Average Marks")
  print("8. Count Students")
  print("9. Exit")
  choice = int(input("Enter your choice: "))
  if choice == 1:
    roll = input("Enter Roll Number: ")
    name = input("Enter Name: ")
    marks = float(input("Enter Marks: "))
    students[roll] = {
        "Name": name,
        "Marks": marks
    }
    print("Student Added Successfully!")

  elif choice == 2:
    if len(students) == 0:
      print("No student records found.")
    else:
      print("\nStudent Records:")
      for roll, details in students.items():
        print("Roll No:", roll)
        print("Name:", details["Name"])
        print("Marks:", details["Marks"])
        print("----------------------")

  elif choice == 3:
    roll = input("Enter Roll Number to Search: ")
    if roll in students:
      print("Student Found")
      print("Name:", students[roll]["Name"])
      print("Marks:", students[roll]["Marks"])
    else:
      print("Student Not Found!")

  elif choice == 4:
    roll = input("Enter Roll Number to Update: ")
    if roll in students:
      marks = float(input("Enter New Marks: "))
      students[roll]["Marks"] = marks
      print("Marks Updated Successfully!")
    else:
      print("Student Not Found!")

  elif choice == 5:
    roll = input("Enter Roll Number to Delete: ")
    if roll in students:
      del students[roll]
      print("Student Deleted Successfully!")
    else:
      print("Student Not Found!")

  elif choice == 6:
    if len(students) == 0:
      print("No student records found.")
    else:
      top_roll = ""
      top_name = ""
      top_marks = -1
      for roll, details in students.items():
        if details["Marks"] > top_marks:
          top_roll = roll
          top_name = details["Name"]
          top_marks = details["Marks"]
      print("\nTop Student")
      print("Roll No:", top_roll)
      print("Name:", top_name)
      print("Marks:", top_marks)
  elif choice == 7:
    if len(students) == 0:
      print("No student records found.")
    else:
      total_marks = 0
      for roll, details in students.items():
        total_marks += details["Marks"]
      average_marks = total_marks / len(students)
      print("\nAverage Marks:", average_marks)
  elif choice == 8:
    if len(students) == 0:
      print("No student records found.")
    else:
      print("\nTotal Number of Students:", len(students))
  elif choice == 9:
    print("Exiting the program.")
    break
  else:
    print("Invalid choice. Please try again.")
