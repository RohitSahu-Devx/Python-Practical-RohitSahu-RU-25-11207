# Name: Rohit Sahu | Roll No: RU-25-11207 | Unit: 3 | Question: 3.2
"""Employee payroll using inheritance, overriding and polymorphism."""


class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id = emp_id
        self.name = name
        self.department = department
        self.base_salary = float(base_salary)

    def calculate_salary(self):
        return self.base_salary

    def display_info(self):
        return (f"{self.emp_id:<8} {self.name:<18} {self.department:<15} "
                f"₹{self.calculate_salary():>10,.2f}")


class FullTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, base_salary, hra, da, bonus):
        super().__init__(emp_id, name, department, base_salary)
        self.hra, self.da, self.bonus = map(float, (hra, da, bonus))

    def calculate_salary(self):
        return self.base_salary + self.hra + self.da + self.bonus


class PartTimeEmployee(Employee):
    def __init__(self, emp_id, name, department, hourly_rate, hours_worked):
        super().__init__(emp_id, name, department, 0)
        self.hourly_rate = float(hourly_rate)
        self.hours_worked = float(hours_worked)

    def calculate_salary(self):
        return self.hourly_rate * self.hours_worked


class Intern(Employee):
    def __init__(self, emp_id, name, department, stipend, attendance_factor):
        super().__init__(emp_id, name, department, 0)
        self.stipend = float(stipend)
        self.attendance_factor = float(attendance_factor)

    def calculate_salary(self):
        return self.stipend * self.attendance_factor


def main():
    employees = [
        FullTimeEmployee("E101", "Aarav", "IT", 40000, 8000, 4000, 5000),
        PartTimeEmployee("E102", "Diya", "Support", 350, 80),
        Intern("E103", "Kabir", "Design", 12000, 0.90),
    ]
    print("--- MONTHLY PAYROLL REPORT ---")
    print(f"{'ID':<8} {'Name':<18} {'Department':<15} {'Salary':>13}")
    print("-" * 58)
    total = 0
    for employee in employees:  # Polymorphic method call
        print(employee.display_info())
        total += employee.calculate_salary()
    print("-" * 58)
    print(f"Total monthly expenditure: ₹{total:,.2f}")


if __name__ == "__main__":
    main()
