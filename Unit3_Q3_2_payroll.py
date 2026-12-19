# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 3 | Question: 3.2


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = base_salary

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        print(self.emp_id, self.name, self.department, "Salary:", self.calculate_salary())


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra = hra
        self.da = da
        self.bonus = bonus

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, rate, hours):
        super().__init__(emp_id, name, department, 0)
        self.rate = rate
        self.hours = hours

    def calculate_salary(self):
        return self.rate * self.hours


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance):
        super().__init__(emp_id, name, department, stipend)
        self.attendance = attendance      # in percent

    def calculate_salary(self):
        return self.base_salary * self.attendance / 100


staff = [
    FullTimeEmployee(1, "Rahul", "CSE", 50000, 10000, 5000, 3000),
    PartTimeEmployee(2, "Amit", "Maths", 500, 80),
    Intern(3, "Neha", "CSE", 10000, 90),
]

print("----- Monthly Payroll -----")
total = 0
for emp in staff:                 # polymorphism
    emp.display_info()
    total += emp.calculate_salary()
print("Total expenditure:", total)
