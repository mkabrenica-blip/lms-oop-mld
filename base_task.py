
class AcademicTask:
    def __init__(self, title, max_points):
        self.title = title
        self.max_points = max_points
        self.score = 0
        self.is_graded = False

    def get_details(self):
        print(f"Task Title: {self.title}")
        print(f"Maximum Points: {self.max_points}")
        print(f"Score: {self.score}")
