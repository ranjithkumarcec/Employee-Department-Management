
import pymysql

# DATABASE CONNECTION

conn = pymysql.connect(
    host="localhost",
    user="root",
    password="123456",
    autocommit=True)

cursor = conn.cursor()

# Create database
cursor.execute("CREATE DATABASE IF NOT EXISTS crud_app")
cursor.execute("USE crud_app")

# CREATE DEPARTMENTS TABLE


cursor.execute("""CREATE TABLE IF NOT EXISTS departments (
    DepartmentID INT PRIMARY KEY,
    DepartmentName VARCHAR(100) NOT NULL UNIQUE)""")

# CREATE EMPLOYEES TABLE

cursor.execute("""CREATE TABLE IF NOT EXISTS employees (
    EmployeeID INT AUTO_INCREMENT PRIMARY KEY,
    Name VARCHAR(100) NOT NULL,
    Email VARCHAR(100) UNIQUE,
    DepartmentID INT,
    FOREIGN KEY (DepartmentID)
    REFERENCES departments(DepartmentID))""")

print("Database connected successfully!")
print("Tables created successfully!")


# CREATE - ADD DEPARTMENT

def add_department():
    try:
        department_id = int(input("Enter Department ID: "))
        department_name = input("Enter Department Name: ")

        sql = """
        INSERT INTO departments
        (DepartmentID, DepartmentName)
        VALUES (%s, %s)
        """

        cursor.execute(sql, (department_id, department_name))

        print("Department added successfully!")

    except Exception as e:
        print("Error:", e)


# CREATE - ADD EMPLOYEE

def add_employee():
    try:
        name = input("Enter Employee Name: ")
        email = input("Enter Employee Email: ")
        department_id = int(input("Enter Department ID: "))

        sql = """
        INSERT INTO employees
        (Name, Email, DepartmentID)
        VALUES (%s, %s, %s)
        """

        cursor.execute(sql, (name, email, department_id))

        print("Employee added successfully!")

    except Exception as e:
        print("Error:", e)


# READ - VIEW DEPARTMENTS

def view_departments():
    cursor.execute("SELECT * FROM departments")

    departments = cursor.fetchall()

    print("\n--- DEPARTMENT DETAILS ---")

    if departments:
        for department in departments:
            print(department)
    else:
        print("No departments found.")


# READ - VIEW EMPLOYEES WITH JOIN

def view_employees():
    sql = """
    SELECT
        e.EmployeeID,
        e.Name,
        e.Email,
        d.DepartmentName
    FROM employees e
    LEFT JOIN departments d
    ON e.DepartmentID = d.DepartmentID
    """

    cursor.execute(sql)

    employees = cursor.fetchall()

    print("\n--- EMPLOYEE DETAILS ---")

    if employees:
        for employee in employees:
            print(employee)
    else:
        print("No employees found.")


# UPDATE - EMPLOYEE

def update_employee():
    try:
        employee_id = int(input("Enter Employee ID to update: "))
        name = input("Enter new name: ")
        email = input("Enter new email: ")
        department_id = int(input("Enter new Department ID: "))

        sql = """
        UPDATE employees
        SET Name = %s,
            Email = %s,
            DepartmentID = %s
        WHERE EmployeeID = %s
        """

        cursor.execute(
            sql,
            (name, email, department_id, employee_id))

        if cursor.rowcount > 0:
            print("Employee updated successfully!")
        else:
            print("Employee ID not found.")

    except Exception as e:
        print("Error:", e)


# UPDATE - DEPARTMENT

def update_department():
    try:
        department_id = int(input("Enter Department ID to update: "))
        department_name = input("Enter new Department Name: ")

        sql = """
        UPDATE departments
        SET DepartmentName = %s
        WHERE DepartmentID = %s
        """

        cursor.execute(sql, (department_name, department_id))

        if cursor.rowcount > 0:
            print("Department updated successfully!")
        else:
            print("Department ID not found.")

    except Exception as e:
        print("Error:", e)


# DELETE - EMPLOYEE

def delete_employee():
    try:
        employee_id = int(input("Enter Employee ID to delete: "))

        sql = "DELETE FROM employees WHERE EmployeeID = %s"

        cursor.execute(sql, (employee_id,))

        if cursor.rowcount > 0:
            print("Employee deleted successfully!")
        else:
            print("Employee ID not found.")

    except Exception as e:
        print("Error:", e)


# DELETE - DEPARTMENT

def delete_department():
    try:
        department_id = int(input("Enter Department ID to delete: "))

        sql = """
        DELETE FROM departments
        WHERE DepartmentID = %s
        """

        cursor.execute(sql, (department_id,))

        if cursor.rowcount > 0:
            print("Department deleted successfully!")
        else:
            print("Department ID not found.")

    except Exception as e:
        print("Error: Cannot delete department if employees are assigned.")
        print(e)


# MAIN MENU

while True:

    print("\n===================================")
    print(" EMPLOYEE - DEPARTMENT MANAGEMENT")
    print("===================================")

    print("1. Add Department")
    print("2. Add Employee")
    print("3. View Departments")
    print("4. View Employees (JOIN)")
    print("5. Update Employee")
    print("6. Update Department")
    print("7. Delete Employee")
    print("8. Delete Department")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_department()

    elif choice == "2":
        add_employee()

    elif choice == "3":
        view_departments()

    elif choice == "4":
        view_employees()

    elif choice == "5":
        update_employee()

    elif choice == "6":
        update_department()

    elif choice == "7":
        delete_employee()

    elif choice == "8":
        delete_department()

    elif choice == "9":
        print("Exiting application...")
        break

    else:
        print("Invalid choice! Try again.")

# CLOSE DATABASE

cursor.close()
conn.close()

print("Database connection closed.")
