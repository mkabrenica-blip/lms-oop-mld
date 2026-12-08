
from student import StudentProfile
from essay_task import Essay
from quiz_task import Quiz
from batch_grader import BatchGrader
from course_portal import CoursePortal

student = StudentProfile("Messi", 101, 200)

essay = Essay("Importance of Education", 100, 500)
quiz = Quiz("Python OOP Quiz", 100, 20)

essay.submit_work(600)
quiz.submit_work(18)

portal = CoursePortal()

portal.accept_submission(student, essay)
portal.accept_submission(student, quiz)

submissions = portal.get_submissions()

assignment_list = [
    submission["task"] for submission in submissions
]


grader = BatchGrader()
grader.process_grades(assignment_list, student)

print("\n===== STUDENT FINAL RESULTS =====")
print("Student Name:", student.student_name)
print("Student ID:", student.student_id)
print("Total Score:", student.get_current_score())
