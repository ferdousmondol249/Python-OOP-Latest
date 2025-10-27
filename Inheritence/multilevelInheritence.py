# child---> parent --> grandparent menas child --> grandparent:  multilevel inheritence


class Student:
    def __init__(self, name):
        self.name=name




class StudentId(Student):

    def __init__(self,stdId, name):
        self.stdId=stdId
        super().__init__(name)



class DepartMent(StudentId):
    def __init__(self, dept, name, stdId):
        self.dept=dept
        super().__init__(name, stdId)

    def display(self):
        print(f"student name: {self.name}")
        print(f"student id: {self.stdId}")
        print(f"student department: {self.dept}")

obj=DepartMent('Cse','ashik','1234')

obj.display()