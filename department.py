class Department:
    all = []

    def __init__(self, name):
        self.name = name
        self.employees = []
        Department.all.append(self)

    def add_employee(self, employee):
        """Add an employee to this department"""
        if employee not in self.employees:
            self.employees.append(employee)
            employee.department = self

    def list_employees(self):
        """Return all employee names in this department"""
        return [emp.name for emp in self.employees]

    def average_salary(self):
        """Return average salary of employees in this department"""
        if not self.employees:
            return 0
        total = sum(emp.salary for emp in self.employees)
        return total / len(self.employees)

    def __repr__(self):
        return f"<Department: {self.name}>"
