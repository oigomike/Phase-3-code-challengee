class Review:
    all = []

    def __init__(self, year, summary, employee):
        self.year = year
        self.summary = summary
        self.employee = employee
        Review.all.append(self)

    def __repr__(self):
        return f"<Review {self.year}: {self.summary} for {self.employee.name}>"
