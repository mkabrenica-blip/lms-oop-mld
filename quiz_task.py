
from base_task import AcademicTask


class Quiz(AcademicTask):

    def __init__(self, title, max_points, total_questions):
        super().__init__(title, max_points)

        # Private attribute
        self.__total_questions = total_questions

        # Public attribute
        self.correct_answers = 0

    def submit_work(self, correct_answers: int):
        self.correct_answers = correct_answers
        print(f"Quiz submitted: {self.title}")

    def grade_work(self):

        # Calculate score based on correct answers
        self.score = (self.correct_answers / self.__total_questions) * self.max_points

        self.is_graded = True

        return self.score

    def get_details(self):
        print(f"QUIZ: {self.title}")
        print(f"Total Questions: {self.__total_questions}")
        print(f"Correct Answers: {self.correct_answers}")
        print(f"Final Score: {self.score}/{self.max_points}")
