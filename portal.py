class CoursePortal:
    def __init__(self):
        self.__is_locked = False
        self.__submissions = []

    @property
    def is_locked(self):
        return self.__is_locked

    def lock_portal(self):
        self.__is_locked = True
        print("The portal is now locked.")

    def accept_submission(self, student, task):
        if self.__is_locked:
            raise PermissionError(
                "Submission failed! The portal is locked."
            )

        self.__submissions.append({
            "student": student,
            "task": task
        })

        print("Submission accepted successfully!")

    def get_submissions(self):
        return self.__submissions.copy()

