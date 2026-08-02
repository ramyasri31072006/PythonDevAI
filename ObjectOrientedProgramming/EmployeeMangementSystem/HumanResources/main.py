from employee import *

def main():
    print("Company Name :", Employee.Company_name)
    print("Employees Before :", Employee.TotalEmployees)

    E1 = Employee(emp_id=101, name="Ravi Kumar",
                  department="Engineering", salary=60000)

    E2 = Employee(emp_id=102, name="Anita Sharma",
                  department="Finance", salary=75000)

    print(E1)
    print(E2)

    print("Employees After :", Employee.get_total_employees())

    print("PF for E1 :", E1.calculate_pf())

    try:
        print("After 10% Hike :", E1.apply_hike(10))
    except ValueError as e:
        print("Blocked:", e)

    E1.transfer_department("Data Science")

    print("Valid Salary(9000):", Employee.is_valid_salary(9000))

    try:
        E1.salary = 5000
    except ValueError as e:
        print("Blocked:", e)

    print("Protected :", E1._department)
    print("Private :", E1._Employee__pan_number)


if __name__ == "__main__":
    main()