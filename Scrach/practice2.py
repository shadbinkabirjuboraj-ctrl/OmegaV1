class Student:
    def __init__(self, name, course, age):
        self.name = name
        self.course = course
        self.age = age
    def show_details(self):
        print(f'{self.name}, aged {self.age}, is studying {self.course}')
    def change_course(self, new_course):
        self.course = new_course

student1 = Student("John", 'python', 25)
student2 = Student("Mike", 'CSE', 24)

student1.show_details()
student2.show_details()

student1.change_course(input(f'Enter your new course, {student1.name} : '))

student1.show_details()
student2.show_details()