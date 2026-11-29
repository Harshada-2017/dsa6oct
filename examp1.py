import grade
import datetime
class Student:
    def __init__(self,name,marks,rollno):
        self.name=name
        self.__marks=marks
        self.rollno=rollno
        self.adddate=datetime.date.today()
        
    def display(self): # method
        print("name:",self.name)
        print("marks:",self.get_marks())
        print("rollno:",self.rollno)
        print("Admission date:",self.adddate)
        
    def get_marks(self):
        return self.__marks
    
    def set_marks(self,marks):
        try:
            if self.__marks<0 or self.__marks>100:
                raise ValueError("Invalid marks ")

            if marks<0 or marks>100:
                raise ValueError("Invalid ")
            self.__marks=marks
        
        except ValueError as e:
            print(e)
        
    def calculate(self):
        if self.__marks<0 or self.__marks>100:
            print("cannot calculate")
            return
        if self.get_marks()>=90:
            print("A")
        elif self.get_marks()>=75:
            print("B")
        else:
            print("F")
        
        
s1=Student("Harsh",78,12) # s1 is the object
s1.display()
s1.get_marks()
s1.set_marks(56)
print("Updated marks",s1.get_marks()) # fakt updated marks baghnyasathi
s1.calculate()
print(grade.calculate(s1.get_marks()))
# class Employee:
#     def __init__(self,name,empid,salary):
#         self.name=name
#         self.empid=empid
#         self.salary=salary
#     def display(self):
#         print("name:",self.name)
#         print("empid:",self.empid)
#         print("salary:",self.salary)
# s1=Employee("Harsh",45,12895) # s1 is the object
# s1.display()