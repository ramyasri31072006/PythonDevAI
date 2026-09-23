class Employee:
    Company_name = "TechCrop Solutions"
    TotalEmployees = 0
    pf_percentage = 12.0
    MIN_SALARY = 15000
    MAX_SALARY = 500000

    def __init__(self, emp_id=0, name="", department="", salary=15000, pan_number=""):
        self.name = name
        self._emp_id = emp_id
        self._department = department
        self._salary = salary
        self.__pan_number = pan_number

        Employee.increment_count()

    # Read-only Property
    @property
    def emp_id(self):
        return self._emp_id

    # Salary Property
    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self, val):
        if not isinstance(val, (int, float)):
            raise TypeError("Salary must be an integer or float.")

        if val < Employee.MIN_SALARY or val > Employee.MAX_SALARY:
            raise ValueError(
                f"Salary must be between {Employee.MIN_SALARY} and {Employee.MAX_SALARY}, got {val}"
            )

        self._salary = val

    # Apply Hike
    def apply_hike(self, percent):
        if percent < 0 or percent > 50:
            raise ValueError("Hike percentage must be between 0 and 50.")

        self._salary += self._salary * percent / 100
        return self._salary

    # PF Calculation
    def calculate_pf(self):
        return (self._salary * Employee.pf_percentage) / 100

    # Transfer Department
    def transfer_department(self, new_dept):
        print(f"Employee transferred from {self._department} to {new_dept}")
        self._department = new_dept

    # Class Methods
    @classmethod
    def increment_count(cls):
        cls.TotalEmployees += 1

    @classmethod
    def get_total_employees(cls):
        return cls.TotalEmployees

    # Static Method
    @staticmethod
    def is_valid_salary(amount):
        return Employee.MIN_SALARY <= amount <= Employee.MAX_SALARY

    # String Representation
    def __str__(self):
        return (f"Employee[{self._emp_id}] {self.name} | "
                f"{self._department} | Rs.{self._salary:.2f}")