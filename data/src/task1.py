import csv
class InvalidSalaryError(Exception):
    pass
def bonus(salary, rate=0.1, *extras, **options):
    total = salary * rate + sum(extras)

    if "cap" in options:
        total = min(total, options["cap"])
    return total
class Employee:
    def __init__(self, name, salary):
        if salary < 0:
            raise InvalidSalaryError(f"Invalid salary: {salary}")
        self.name = name
        self.salary = salary
    def annual_salary(self):
        return self.salary * 12
    def get_details(self):
        return f"Employee: {self.name}, Salary: {self.salary}"
class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)
        self.team_size = team_size
    def get_details(self):
        return (
            f"Manager: {self.name}, "
            f"Salary: {self.salary}, "
            f"Team size: {self.team_size}"
        )
employees = [
    {"name": "Arun", "department": "Sales", "salary": 30000, "city": "Chennai"},
    {"name": "Priya", "department": "HR", "salary": 45000, "city": "Chennai"},
    {"name": "Rahul", "department": "IT", "salary": 60000, "city": "Bangalore"},
    {"name": "Divya", "department": "IT", "salary": 75000, "city": "Chennai"},
    {"name": "Karthik", "department": "Finance", "salary": 90000, "city": "Mumbai"},
    {"name": "Meena", "department": "Sales", "salary": 52000, "city": "Bangalore"},
    {"name": "Suresh", "department": "IT", "salary": 68000, "city": "Chennai"},
    {"name": "Anitha", "department": "HR", "salary": 48000, "city": "Mumbai"}
]
above_50000 = [
    emp["name"] for emp in employees if emp["salary"] > 50000
]
print("Above 50000:", above_50000)
raised_salaries = list(
    map(lambda emp: emp["salary"] * 1.10, employees)
)
print("After 10% raise:", raised_salaries)
chennai_employees = list(
    filter(lambda emp: emp["city"] == "Chennai", employees)
)
print("Chennai:", [emp["name"] for emp in chennai_employees])
employee = Employee("Yogesh", 30000)
print(employee.get_details())
print("Annual salary:", employee.annual_salary())
manager = Manager("Arun", 80000, 5)
print(manager.get_details())
try:
    invalid_employee = Employee("Test", -500)
except InvalidSalaryError as e:
    print("Error:", e)
finally:
    print("Transaction finished")
salaries = [30000, 0, 45000, 60000, 90000, 75000]
for salary in salaries:
    if salary == 0:
        continue
    print("Salary:", salary)
    if salary > 85000:
        break
print("Bonus:", bonus(50000, 0.1, 1000, 2000, cap=5000))
