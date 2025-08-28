from department import Department
from employee import Employee

dept1 = Department("IT")
dept2 = Department("HR")

emp1 = Employee("Alice", 70000)
emp2 = Employee("Bob", 60000)
emp3 = Employee("Charlie", 50000)

dept1.add_employee(emp1)
dept1.add_employee(emp2)
dept2.add_employee(emp3)

emp1.add_review(2022, "Excellent performance")
emp2.add_review(2023, "Good teamwork")
emp3.add_review(2021, "Needs improvement")

print(dept1.list_employees())       
print(dept1.average_salary())       
print(emp1.get_reviews())           
