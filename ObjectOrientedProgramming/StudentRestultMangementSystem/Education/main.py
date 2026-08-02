from student import *

def main():
    s1 = Student(101, "Ravi Kumar", "CSE")
    s2 = Student(102, "Anitha Sharma", "ECE")

    s1.add_marks("Physics", 73)
    s1.add_marks("Chemistry", 57)
    s1.add_marks("Maths", 96)
    s1.add_marks("Social", 86)
    s1.add_marks("Telugu", 79)

    s2.add_marks("Physics", 32)
    s2.add_marks("Chemistry", 45)
    s2.add_marks("Maths", 25)
    s2.add_marks("Social", 76)
    s2.add_marks("Telugu", 79)

    print(s1)
    print(s2)

    print("s1 passed :", s1.has_passed())
    print("s2 passed :", s2.has_passed())

    s1.change_branch("IT")

    try:
        Student.is_valid_mark(105)
    except ValueError as e:
        print("Blocked:", e)

    try:
        s1.add_marks("Biology", 150)
    except ValueError as e:
        print("Blocked:", e)

    try:
        s1.average = 95
    except AttributeError as e:
        print("Blocked (write average):", e)

    try:
        s1._roll_number = 201          
    except AttributeError as e:
        print("Blocked (write roll):", e)

    print("protected\t\t:", s1._branch)
    print("private\t\t\t:", s1._Student__marks)


if __name__ == "__main__":
    main()