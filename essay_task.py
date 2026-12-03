
from base_task import AcademicTask


class Essay(AcademicTask):

    def __init__(self, title, max_points, minimum_words):
        super().__init__(title, max_points)

    #private
        self.__minimum_words = minimum_words
        self.submitted_word_count = 0

    def submit_work(self, word_count: int):
        self.submitted_word_count = word_count
        print(f"Essay submitted: {self.title}")

    def grade_work(self):
        if self.submitted_word_count >= self.__minimum_words:
            self.score = self.max_points
        else:
            #20% penalty
            self.score = self.max_points - (self.max_points * 0.20)

        self.is_graded = True
        return self.score

    def get_details(self):
        print(f"[ESSAY] {self.title}")
        print(f"Submitted Words: {self.submitted_word_count}")
        print(f"Minimum Words: {self.__minimum_words}")
        print(f"Final Score: {self.score}/{self.max_points}")
