import mysql.connector

# ---------------- CONNECT TO DATABASE ----------------

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="sakshi200410@",
    database="employee_db"
)

cursor = db.cursor()

# ---------------- FUNCTIONS ----------------

def add_employee():
    print("\n--- Add New Employee ---")
    name = input("Enter Name: ")
    email = input("Enter Email: ")
    phone = input("Enter Phone: ")
    address = input("Enter Address: ")
    post = input("Enter Post: ")
    salary = float(input("Enter Salary: "))

    sql = "INSERT INTO employees (name, email, phone, address, post, salary) VALUES (%s, %s, %s, %s, %s, %s)"
    values = (name, email, phone, address, post, salary)

    cursor.execute(sql, values)
    db.commit()
    print("Employee added successfully!")


def display_employees():
    print("\n--- All Employees ---")
    cursor.execute("SELECT * FROM employees")
    records = cursor.fetchall()

    for row in records:
        print(row)


def update_employee():
    print("\n--- Update Employee ---")
    emp_id = int(input("Enter Employee ID: "))
    email = input("Enter new Email: ")
    phone = input("Enter new Phone: ")
    address = input("Enter new Address: ")

    sql = "UPDATE employees SET email=%s, phone=%s, address=%s WHERE id=%s"
    values = (email, phone, address, emp_id)

    cursor.execute(sql, values)
    db.commit()
    print("Employee updated successfully!")


def promote_employee():
    print("\n--- Promote Employee ---")
    emp_id = int(input("Enter Employee ID: "))
    increment = float(input("Enter salary increment: "))

    cursor.execute("SELECT salary FROM employees WHERE id=%s", (emp_id,))
    result = cursor.fetchone()

    if result:
        new_salary = result[0] + increment
        cursor.execute("UPDATE employees SET salary=%s WHERE id=%s", (new_salary, emp_id))
        db.commit()
        print(" Employee promoted successfully!")
    else:
        print(" Employee not found!")


def remove_employee():
    print("\n--- Remove Employee ---")
    emp_id = int(input("Enter Employee ID: "))

    cursor.execute("DELETE FROM employees WHERE id=%s", (emp_id,))
    db.commit()
    print("Employee deleted successfully!")


def search_employee():
    print("\n--- Search Employee ---")
    emp_id = int(input("Enter Employee ID: "))

    cursor.execute("SELECT * FROM employees WHERE id=%s", (emp_id,))
    record = cursor.fetchone()

    if record:
        print("Employee Found:")
        print(record)
    else:
        print(" Employee not found!")


# ---------------- MAIN MENU ----------------

def menu():
    while True:
        print("\n========== EMPLOYEE MANAGEMENT SYSTEM ==========")
        print("1. Add Employee")
        print("2. Display All Employees")
        print("3. Update Employee")
        print("4. Promote Employee")
        print("5. Remove Employee")
        print("6. Search Employee")
        print("7. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_employee()
        elif choice == "2":
            display_employees()
        elif choice == "3":
            update_employee()
        elif choice == "4":
            promote_employee()
        elif choice == "5":
            remove_employee()
        elif choice == "6":
            search_employee()
        elif choice == "7":
            print("Thank you! Exiting...")
            break
        else:
            print("Invalid choice! Try again.")


# ---------------- START PROGRAM ----------------

menu()