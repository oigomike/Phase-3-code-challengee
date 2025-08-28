from review import Review

class Employee:
    all = []

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.department = None
        self.reviews = []
        Employee.all.append(self)

    def add_review(self, year, summary):
        """Create and add a review for this employee"""
        review = Review(year, summary, self)
        self.reviews.append(review)
        return review

    def get_reviews(self):
        """Return all reviews for this employee"""
        return self.reviews

    def __repr__(self):
        dept = self.department.name if self.department else "No Dept"
        return f"<Employee: {self.name}, Salary: {self.salary}, Dept: {dept}>"
