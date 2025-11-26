# NURSERY ENROLLMENT & SCHEDULING SYSTEM #
def show_dashboard():
    print("="*60)
    print("       NURSERY ENROLLMENT & SCHEDULING SYSTEM ")
    print("="*60)
    print("Welcome! Please fill out the enrollment form below.")
    print("-"*60)

def enroll_student(student_count):
    print(f"\n--- ENROLLING STUDENT #{student_count + 1} ---\n")

    # Validate full name (letters and spaces only)
    while True:
        full_name = input(" Full Name: ").strip()
        if not full_name.replace(" ", "").isalpha():
            print(" Please enter a valid name (letters and spaces only).")
        elif full_name == "":
            print(" Name cannot be empty.")
        else:
            break

    #  Validate age (1–6)
    while True:
        try:
            age = int(input(" Age: ").strip())
            if age < 1 or age > 6:
                print(" Nursery is for children 1 to 6 years old. Please enter a valid age.")
                continue
            break
        except ValueError:
            print(" Please enter a numeric age.")

    # Validate birth month
    valid_months = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]
    while True:
        birth_month = input(" Birth Month: ").strip().capitalize()
        if birth_month not in valid_months:
            print(" Please enter a valid month (e.g., January, February, ...).")
        else:
            break

    # Validate birth day (1–31)
    while True:
        try:
            birth_day = int(input(" Birth Day: ").strip())
            if birth_day < 1 or birth_day > 31:
                print(" Please enter a valid day between 1 and 31.")
            else:
                break
        except ValueError:
            print(" Please enter a numeric day.")

    # Validate birth year (realistic range)
    while True:
        try:
            birth_year = int(input(" Birth Year: ").strip())
            if birth_year < 2019 or birth_year > 2024:
                print(" Please enter a valid year (between 2019 and 2024).")
            else:
                break
        except ValueError:
            print(" Please enter a numeric year.")

    # Other basic details
    birth_place = input(" Place of Birth: ").strip()
    guardian = input(" Parent/Guardian Name: ").strip()
    guardian_contact = input(" Parent/Guardian Contact Number: ").strip()
    favorite_activity = input(" Favorite Thing to Do: ").strip()

    # Validate schedule choice
    print("\nPlease select your preferred class schedule:")
    print("1.  Morning Session (Mon & Tue 8:00 AM - 11:00 AM)")
    print("2.  Afternoon Session (Wed & Thu 1:00 PM - 4:00 PM)")
    print("3.  Midweek Session (Wed, Thu & Fri 8:00 AM - 12:00 PM)")
    print("4.  Full Week Morning (Mon - Fri 8:00 AM - 11:00 AM)")
    print("5.  Full Week Afternoon (Mon - Fri 1:00 PM - 4:00 PM)")

    while True:
        choice = input("Enter 1, 2, 3, 4, or 5: ").strip()
        if choice not in ["1", "2", "3", "4", "5"]:
            print(" Please enter a valid choice (1–5).")
        else:
            break

    # Schedule and teacher mapping
    schedules = {
        "1": "Morning Session (Mon & Tue 8:00 AM - 11:00 AM)",
        "2": "Afternoon Session (Wed & Thu 1:00 PM - 4:00 PM)",
        "3": "Midweek Session (Wed, Thu & Fri 8:00 AM - 12:00 PM)",
        "4": "Full Week Morning (Mon - Fri 8:00 AM - 11:00 AM)",
        "5": "Full Week Afternoon (Mon - Fri 1:00 PM - 4:00 PM)"
    }

    teachers = {
        "1": ("Ms. Anna Cruz", "0917-111-2222"),
        "2": ("Mr. Leo Santos", "0928-333-4444"),
        "3": ("Ms. Sarah Lopez", "0935-876-4321"),
        "4": ("Mr. John Perez", "0906-555-7890"),
        "5": ("Ms. Carla Reyes", "0919-777-8888")
    }

    schedule = schedules[choice]
    teacher_name, teacher_contact = teachers[choice]

    # Display enrollment summary
    print("\n" + "="*60)
    print(f" ENROLLMENT CONFIRMATION #{student_count + 1} ")
    print("="*60)
    print(f"Student Name     : {full_name}")
    print(f"Age              : {age}")
    print(f"Date of Birth    : {birth_month} {birth_day}, {birth_year}")
    print(f"Place of Birth   : {birth_place}")
    print(f"Guardian/Parent  : {guardian}")
    print(f"Contact Number   : {guardian_contact}")
    print(f"Favorite Activity: {favorite_activity}")
    print(f"Assigned Schedule: {schedule}")
    print("-"*60)
    print(f"Assigned Teacher : {teacher_name}")
    print(f"Teacher Contact  : {teacher_contact}")
    print("-"*60)
    print("Basic Nursery Subjects:")
    subjects = [
        "Counting & Numbers",
        "Alphabet & Phonics",
        "Art & Creativity",
        "Storytelling & Reading",
        "Music & Rhythm",
        "Nature & Discovery",
        "Social Skills & Manners"
    ]
    for subject in subjects:
        print(f"  - {subject}")
    print("-"*60)
    print(f"  Congratulations, {full_name}! You are officially enrolled!")
    print("="*60)

    return student_count + 1

def main():
    show_dashboard()
    student_count = 0

    while True:
        student_count = enroll_student(student_count)
        again = input("\nWould you like to enroll another student? (yes/no): ").strip().lower()
        if again != "yes":
            break

    print(f"Total Students Enrolled Today: {student_count}")
    print("We look forward to seeing all our bright young learners soon!")
    print("\nThank you for using the Nursery Enrollment System!")

if __name__ == "__main__":
    main()l