class Student:
    college_name = "Aditya Institute of Technology"
    total_students = 0
    pass_marks = 35
    MAX_SUBJECTS = 5

    def __init__(self, roll_number, name, branch):
        self._roll_number = roll_number
        self.name = name
        self._branch = branch
        self.__marks = {}

        Student.total_students += 1

    @property
    def roll_no(self):
        return self._roll_number

    @property
    def average(self):
        if len(self.__marks) == 0:
            return 0.0
        return sum(self.__marks.values()) / len(self.__marks)

    @property
    def grade(self):
        if self.average >= 90:
            return "A+"
        elif self.average >= 75:
            return "A"
        elif self.average >= 60:
            return "B"
        elif self.average >= Student.pass_marks:
            return "C"
        else:
            return "F"

    def add_marks(self, subject, mark):
        if len(self.__marks) > Student.MAX_SUBJECTS:
            raise ValueError("Only five subjects are allowed.")
        
        if not isinstance(mark, (int, float)):
                    raise TypeError("Marks must be an integer or float.")

        if mark < 0 or mark > 100:
            raise ValueError(f"Mark must be in between 0 t0 100,got {mark}")
        
        if self.is_valid_mark(mark):
            self.__marks[subject] = mark

    def get_marks(self):
        return self.__marks.copy()

    def has_passed(self):
        for mark in self.__marks.values():
            if mark < Student.pass_marks:
                return False
        return True

    def change_branch(self, new_branch):
        print(f"{self.name} moved from {self._branch} to {new_branch}")
        self._branch = new_branch

    @classmethod
    def get_total_students(cls):
        return cls.total_students

    @staticmethod
    def is_valid_mark(mark):
        
        if mark < 0 or mark > 100:
            return False
        return True

    def __str__(self):
        return (f"Student[{self.roll_no}] {self.name} | "
                f"{self._branch} | "
                f"Average: {self.average:.2f} | "
                f"Grade: {self.grade}")