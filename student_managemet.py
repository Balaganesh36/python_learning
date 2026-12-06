
class Student:

  
    college = "PPG Institute of Technology"
    total_students = 0

    def __init__(self, name, regno, department, marks):

       
        self.name = name
        self.regno = regno
        self.department = department
        self.marks = marks

        Student.total_students += 1


    def display(self):
        print("\n----- STUDENT DETAILS -----")
        print("Name:", self.name)
        print("Register Number:", self.regno)
        print("Department:", self.department)
        print("Marks:", self.marks)
        print("College:", Student.college)


    def check_result(self):

        pass_mark = 40

        if self.marks >= pass_mark:
            print(self.name, "is PASS")
        else:
            print(self.name, "is FAIL")

    

    @classmethod
    def show_total_students(cls):
        print("Total Students:", cls.total_students)

    @staticmethod
    def welcome():
        print("\nWelcome to Student Management System")

    @staticmethod
    def check_eligibility(marks):
        if marks >= 75:
            print("Eligible for scholarship")
        else:
            print("Not eligible for scholarship")



Student.welcome()


name=input("enter the name:")
regno=int(input("enter the reno:"))
dep=input("enter the dep:")
mark=int(input("enter the mark"))

s1 = Student(name,regno,dep,mark)



s1.display()
s1.check_result()


Student.show_total_students()


Student.check_eligibility(s1.marks)
