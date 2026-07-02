# # # class Student :
# # #     rollno = 101
    
# # #     def msg(self): #member function
# # #         print("Hello, I am a student with roll number")
        
        
# # #         obj = Student() #creating object of class
# # #         print(obj.rollno) #accessing data member   
# # #         obj.msg() #calling member function
# # #         print(obj)

# # class demo :

# #    def __init__(self):
# #     print("This is a constructor")
    
# #    def info(self):
# #         print("one object is created") 
    
# # obj = demo() #creating object of class
# # obj.info()

# # class Hod:
    
# #     def __init__(self,name,age,empid):
# #        self.name = name
# #        self.age = age
# #        self.empid = empid
       
# #     def show(self):
# #            print("Name:", self.name)
# #            print("Age:", self.age)
# #            print("Employee ID:", self.empid)
           
# # obj = Hod("prasad", 45, 1001)
# # obj.show()
# class New :
#      def __init__(self):
#          self.a =10
         
# obj1 = New()
# obj2 = New()
# obj3 = New()
# print(obj1.a)
# print(obj2.a)
# print(obj3.a)

# class New:
#     a = 10
    
#     def __init__(self):
#         self.name = "prasad"
        
        
# obj = New()
# obj2 = New()

# obj3 = New()
# New.a = 20
# print(obj.a)

# class College:
#     college_name = "Sandip Founction College"
#     def __init__(self):
#         self.student_name = "prasad"
        
# principle = College()
# teacher = College()
# accountant = College()

# print("principal=", principle.student_name)
# print("teacher=", teacher.student_name)
# print("accountant=", accountant.student_name)

# College.college_name = "SITRC"
# print("principal=", principle.college_name, principle.student_name)
# print("teacher=", teacher.college_name, teacher.student_name)
# print("accountant=", accountant.college_name, accountant.student_name)
       
# class Student:
#     def __init__(self):
#         self.s_name = "prasad"
#         self.s_rollno = 101
    
#     def getdata(self):
#         self.s_name = "prasad"
        
# obj = Student()
# obj.getdata()
# obj.s_branch = "Computer"
# del obj.s_rollno
# print(obj.__dict__)

# class Student:
#     @staticmethod 
#     def get_personal_detail(firstname, lastname):
#         print("First Name:", firstname)
#         print("Last Name:", lastname)
#     @staticmethod
    
#     def contact_detail(mobilno,rollno):
#         print("contact details=",mobilno,rollno)
# Student.get_personal_detail("prasad","kasabe")
# Student.contact_detail(1234567810,82)

#single inheritance
# class College:
#     def __college_name(self):
#         print("college name= SITRC")
# class Student(College):
    
#     def student_info(self):
#         print("student name= prasad")
#         print("student rollno= 101")
        
# obj = Student()
# obj.college_name()
# obj.student_info()

# class College:
#     def college_name(self):
#         print("college name= SITRC")

# class Student(College):
#     def student_info(self):
#         print("student name= prasad")
#         print("student rollno= 101")

# class Exam(Student):
#     def exam_info(self):
#         print("exam name= midsem")
#         print("exam date= 10/10/2023")

# obj = Exam()
# obj.college_name()
# obj.student_info()
# obj.exam_info()

#multiple inheritance
# class Submarks:
#     def __init__(self):
#         self.math = int(input("Enter marks of math:"))
#         self.DE = int(input("Enter marks of DE:"))
#         self.C = int(input("Enter marks of C language:"))

# class Pracmarks:
#     def __init__(self):
#         self.cprac = int(input("Enter marks of C language practical:"))

# class Result(Submarks, Pracmarks):
#     def __init__(self):
#         Submarks.__init__(self)
#         Pracmarks.__init__(self)
#         self.evaluate()

#     def evaluate(self):
#         if self.math >= 35 and self.DE >= 35 and self.C >= 35 and self.cprac >= 35:
#             print("Result= Pass")
#         else:
#             print("Result= Fail")

# obj = Result()


# abstract class / method
from abc import ABC ,abstractmethod

class Help4code(ABC):
    @abstractmethod
    def training(self):
        pass
    @abstractmethod
    def placement(self):
        pass
    

class Ashish(Help4code): #child class
    def training(self):
        print("c,C++,java")
    def placement(self):
        print("Placement java")
        
class Ankush(Help4code): #child class
    def training(self):
        print("python,django")
    def placement(self):
        print("Placement python")

class Ankit(Help4code): #child class
    def training(self):
        print("c,C++")
    def placement(self):
        print("Placement C++")

obj1=Ashish()
obj1.training() 
obj1.placement()
obj2=Ankush()
obj2.training()
obj2.placement()
obj3=Ankit()
obj3.training()
obj3.placement()


