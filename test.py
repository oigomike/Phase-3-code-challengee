from department import Department
from employee import Employee
from review import Review

dept = Department("Finance")
emp = Employee("David", 80000)
dept.add_employee(emp)

print(dept.list_employees())   
print(dept.average_salary())  

emp.add_review(2024, "Outstanding work")
print(emp.get_reviews())
