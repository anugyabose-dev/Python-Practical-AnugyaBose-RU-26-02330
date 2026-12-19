# Name: Anugya Bose
# ERP: RU-26-02330
# Unit: 3
# Question: 3.2

class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print("ID:", self.emp_id, "| Name:", self.name, "| Dept:", self.department)


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        Employee.__init__(self, emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        # HRA and DA are percentages of base salary
        hra_amount = self.base_salary * self.hra / 100
        da_amount = self.base_salary * self.da / 100
        return self.base_salary + hra_amount + da_amount + self.bonus

    def display_info(self):
        Employee.display_info(self)
        print("Type: Full Time | HRA:", self.hra, "% DA:", self.da, "% Bonus:", self.bonus)


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        Employee.__init__(self, emp_id, name, department, 0)
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked

    def display_info(self):
        Employee.display_info(self)
        print("Type: Part Time | Rate:", self.hourly_rate, "Hours:", self.hours_worked)


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        Employee.__init__(self, emp_id, name, department, 0)
        self.stipend = stipend
        self.attendance = attendance      # in percent

    def calculate_salary(self):
        # stipend reduced according to attendance
        return self.stipend * self.attendance / 100

    def display_info(self):
        Employee.display_info(self)
        print("Type: Intern | Stipend:", self.stipend, "Attendance:", self.attendance, "%")


employees = []    # list of mixed objects

while True:
    print("\n----- PAYROLL MENU -----")
    print("1. Add full time employee")
    print("2. Add part time employee")
    print("3. Add intern")
    print("4. Generate payroll report")
    print("5. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        emp_id = int(input("Employee id: "))
        name = input("Name: ")
        dept = input("Department: ")
        base = float(input("Base salary: "))
        hra = float(input("HRA (%): "))
        da = float(input("DA (%): "))
        bonus = float(input("Bonus: "))
        employees.append(FullTimeEmployee(emp_id, name, dept, base, hra, da, bonus))

    elif choice == "2":
        emp_id = int(input("Employee id: "))
        name = input("Name: ")
        dept = input("Department: ")
        rate = float(input("Hourly rate: "))
        hours = float(input("Hours worked: "))
        employees.append(PartTimeEmployee(emp_id, name, dept, rate, hours))

    elif choice == "3":
        emp_id = int(input("Employee id: "))
        name = input("Name: ")
        dept = input("Department: ")
        stipend = float(input("Fixed stipend: "))
        attendance = float(input("Attendance (%): "))
        employees.append(Intern(emp_id, name, dept, stipend, attendance))

    elif choice == "4":
        if len(employees) == 0:
            print("No employees added yet")
        else:
            print("\n========== MONTHLY PAYROLL REPORT ==========")
            total = 0
            for emp in employees:
                emp.display_info()                 # polymorphism
                salary = emp.calculate_salary()    # polymorphism
                print("Monthly salary:", round(salary, 2))
                print("--------------------------------------------")
                total = total + salary
            print("Total expenditure:", round(total, 2))

    elif choice == "5":
        print("Bye!")
        break

    else:
        print("Invalid choice")