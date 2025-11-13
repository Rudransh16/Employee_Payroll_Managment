import mysql.connector
import os


conn = mysql.connector.connect(user='root',password='root',host='localhost',database='employee_database')
cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS employees (
                    employee_id int PRIMARY KEY,
                    name TEXT,
                    position TEXT,
                    salary REAL)''')


conn.commit()


def display_details(e):
        print("Employee ID:",e[0])
        print("Name:",e[1])
        print("Position:",e[2])
        print("Salary:",e[3])
        print("-------------------")

def add_employee(employee_id, name, position, salary):
    
    cursor.execute("INSERT INTO employees (employee_id, name, position, salary) VALUES (%s, %s, %s, %s)",
                   (employee_id, name, position,salary))
    
    conn.commit()
def view_employees():
    
    cursor.execute("SELECT * FROM employees")
    rows = cursor.fetchall()
    
    employees = []
    for row in rows:
        employee =(row[0], row[1], row[2], row[3])
        employees.append([row[0], row[1], row[2], row[3]])
    return employees

def search_employee(employee_id):
    
    cursor.execute("SELECT * FROM employees WHERE employee_id=%s",(employee_id,))
    row = cursor.fetchone()
    
    if row:
        employee = [row[0], row[1], row[2], row[3]]
        return employee
    else:
        return None

def edit_employee(employee_id, new_employee):
    
    cursor.execute("UPDATE employees SET name=%s, position=%s, salary=%s WHERE employee_id=%s",
                   (name, position, salary, employee_id)) 
    conn.commit()

def delete_employee(employee_id):
    
    cursor.execute("DELETE FROM employees WHERE employee_id=%s", (employee_id,))
    
    conn.commit()
def calculate_total_salary(employees):
        total_salary = sum(employee[3] for employee in employees)
        return total_salary

def generate_payroll_report(employees):
    report_filename = "payroll_report.txt"
    with open(report_filename, "w+") as file:
        file.write("Payroll Report\n")
        file.write("Employee ID | Name | Position | Salary\n")
        for employee in employees:
                str1=str(employee[0])+'|'+str(employee[1])+'|'+str(employee[2])+'|'+str(employee[3])+'\n'
                file.write(str1)
        file.write("\nTotal Salary Expense: $%.2f\n" % calculate_total_salary(employees))
        print("Payroll report saved to", report_filename)
    with open(report_filename) as file:
            a=file.read()
            print(a)

def main_menu():
    print("Employee Payroll Management System")
    print("1. Add Employee")
    print("2. View Employees")
    print("3. Search Employee")
    print("4. Edit Employee Details")
    print("5. Delete Employee")
    print("6. Calculate Total Salary Expense")
    print("7. Generate Payroll Report")
    print("8. Exit")
    choice = input("Enter your choice: ")
    return choice

while True:
    choice = main_menu()

    if choice == '1':
        employee_id = int(input("Enter Employee ID: "))
        name = input("Enter Employee Name: ")
        position = input("Enter Employee Position: ")
        salary = float(input("Enter Employee Salary: $"))
        add_employee(employee_id, name, position, salary)
        print("Employee added successfully.")
    elif choice == '2':
        employees = view_employees()
        if not employees:
            print("No employee records found.")
        else:
            print("Employee Records:")
            for employee in employees:
                display_details(employee)
    elif choice == '3':
        employee_id = int(input("Enter Employee ID to search: "))
        print(employee_id) 
        employee = search_employee(employee_id)
        if employee:
            print("Employee found:")
            display_details(employee)
        else:
            print("No employee with Employee ID [employee_id] found.")
    elif choice == '4':
        employee_id = int(input("Enter Employee ID to edit: "))
        employee = search_employee(employee_id)
        if employee:
            print("Current Employee Details:")
            display_details(employee)
            print("Enter new details:")
            name = input("Name: ")
            position = input("Position: ")
            salary = float(input("Salary: $"))
            new_employee =[employee_id, name, position, salary]
            edit_employee(employee_id, new_employee)
            print("Employee details updated successfully.")
        else:
            print("No employee with Employee ID {employee_id} found.")
    elif choice == '5':
        employee_id = int(input("Enter Employee ID to delete: "))
        employee = search_employee(employee_id)
        if employee:
            delete_employee(employee_id)
            print("Employee deleted successfully.")
        else:
            print("No employee with Employee ID {employee_id} found.")
    elif choice == '6':
        employees = view_employees()
        if not employees:
            print("No employee records found.")
        else:
            total_salary = calculate_total_salary(employees)
            print("Total Salary Expense: $",total_salary)
    elif choice == '7':
        employees = view_employees()
        if not employees:
            print("No employee records found.")
        else:
            generate_payroll_report(employees)
    elif choice == '8':
        conn.close()
        print("Exiting the program...")
        break
    else:
        print("Invalid choice. Please select a valid option.")





