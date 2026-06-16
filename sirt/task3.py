class School:
    def infrastructure(self):
        print("School has good infrastructure")


class Department(School):
    def department_name(self):
        print("Department: AIML")


class Classroom(Department):
    def total_students(self):
        print("Total Students: 60")


obj = Classroom()

obj.infrastructure()
obj.department_name()
obj.total_students()