# Defining the workshops
workshops = ("Game Design", "AI Chatbots", "Robotics")

# Creating the registrations using a dictionary
registrations = {
    "maya": "Game Design",
    "jordan": "AI Chatbots",
    "alex": "Robotics",
    "sam": "Game Design",
    "taylor": "AI Chatbots"
}

# Creating a set to keep the people who are checked in
checked_in = set()

# Used to check if the system should run
running = True

# Creating a function to retrieve a persons name
def get_name():
    name = ""
    while name == "":
        user = input("Enter student name: ")
        name = user.strip().lower()
        if name == "":
            print("Error. Enter a name.")
    return name

# Creating a function to see what workshop a person is in
def get_workshop():
    workshop = ""
    while workshop == "":
        user = input("Enter a workshop number: ")
        if user == "1":
            workshop = workshops[0]
        elif user == "2":
            workshop = workshops[1]
        elif user == "3":
            workshop = workshops[2]
        else:
            print("Invalid choice. Try again.")
    return workshop

# Creating a function to see what the workshops are\
def show_workshops(workshops):
    x = 0
    for i in workshops:
        x += 1
        print(str(x) + ". " + i)

# Creating a function to look up a person who is registered and see their workshop
def look_up(name, registrations):
    if name in registrations:
        print("Workshop: " + registrations[name])
    else:
        print("Student not found.")

# Creating a function to check in a person
def check_in(student, registrations, checked_in):
    if student not in registrations:
        print("Student not found.")
    elif student in checked_in:
        print("This student is already checked in.")
    else:
        checked_in.add(student)
        print(student + " is checked in!")

# Creating a function to print an attendance report on how many are registered, how many and checked in, and show who isn't checked in
def attendance_report(registrations, checked_in):
    registrated = set(registrations)
    not_checked = registrated.difference(checked_in)

    print("\n========== ATTENDANCE REPORT ==========")
    print("Registered students: " + str(len(registrations)))
    print("Checked in: " + str(len(checked_in)))
    print("Still waiting for: " + str(len(not_checked)))

    if len(not_checked) == 0:
        print("Everyone is checked in!")
    else:
        for i in sorted(not_checked):
            print("- " + i)

# Creating a function to remove check in's
def remove_check_in(checked_in):
    if len(checked_in) == 0:
        print("There are no check-ins to remove.")
    else:
        name = checked_in.pop()
        print(name + "'s check-in was removed.")

# Creating a function to clear the check ins
def clear_check_ins(checked_in):
    user = input("Are you sure you want to clear all check-ins? yes/no: ")
    while user.lower() != "yes" and user.lower() != "no":
        print("Error.")
        user = input("Enter yes or no: ")

    if user.lower() == "yes":
        checked_in.clear()
        print("Check-ins cleared.")
    else:
        print("Reset canceled.")

# Creating a function to register new people
def register(registrations, workshops):
    name = get_name()

    if name in registrations:
        print("This student is already registered.")
    else:
        show_workshops(workshops)
        workshop = get_workshop()
        registrations[name] = workshop
        print(name + " is registered for " + workshop + ".")

# Creating a function to change someone's workshop
def change_workshop(registrations, workshops):
    name = get_name()

    if name in registrations:
        print("Current workshop: " + registrations[name])
        show_workshops(workshops)
        workshop = get_workshop()
        registrations[name] = workshop
        print(name + " is now registered for " + workshop + ".")
    else:
        print("Student not found.")

# Creating a function to see how many people are checked into a workshop
def workshop_check_ins(registrations, checked_in, workshops):
    show_workshops(workshops)
    workshop = get_workshop()

    students = set()

    for name in registrations:
        if registrations[name] == workshop:
            students.add(name)

    arrived = students.intersection(checked_in)

    print("\n========== " + workshop.upper() + " CHECK-INS ==========")
    print("Checked in: " + str(len(arrived)))

    if len(arrived) == 0:
        print("Nobody has checked in for this workshop.")
    else:
        for name in sorted(arrived):
            print("- " + name)

# Run the main program
while running == True:
    print("\n========== HACKATHON CHECK-IN ==========")
    print("\n1. View Workshops")
    print("2. Look Up a Registration")
    print("3. Check In a Student")
    print("4. View Attendance Report")
    print("5. Remove One Check-In")
    print("6. Clear All Check-Ins")
    print("7. Register a New Student")
    print("8. Change a Student's Workshop")
    print("9. View Check-Ins for One Workshop")
    print("10. Exit")

    user = input("\nEnter your choice: ")

    if user == "10":
        print("Goodbye!")
        running = False

    elif user == "1":
        show_workshops(workshops)

    elif user == "2":
        name = get_name()
        look_up(name, registrations)

    elif user == "3":
        name = get_name()
        check_in(name, registrations, checked_in)

    elif user == "4":
        attendance_report(registrations, checked_in)

    elif user == "5":
        remove_check_in(checked_in)

    elif user == "6":
        clear_check_ins(checked_in)

    elif user == "7":
        register(registrations, workshops)

    elif user == "8":
        change_workshop(registrations, workshops)

    elif user == "9":
        workshop_check_ins(registrations, checked_in, workshops)

    else:
        print("Invalid choice. Please try again.")


# Reflection Questions

# 1. Why is a tuple a good choice for the workshop names?
# A tuple is good because the workshop names are fixed and should not change. A list would be better if you needed to add or remove workshops.

# 2. What changes in the dictionary when you register a new student?
# A new student name and their workshop are added to the dictionary. When moving a student, their workshop value is updated.

# 3. Which menu option uses set difference and which uses set intersection?
# Option 4 uses set difference to find students who have not checked in. Option 9 uses set intersection to find students checked in for a workshop.

# 4. What does .pop() return?
# .pop() returns and removes an item from the set. You have to check if the set is empty so the program does not cause an error.

# 5. What happens after using .clear()?
# All check-ins are removed from the set. Registrations stay in the dictionary.

        







