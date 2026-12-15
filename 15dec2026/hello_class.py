class Student:
    def __init__(self, name):
        self.name = name

    def greet(self):
        print(f"Hello, {self.name}")

s1 = Student("Dharani")
s2 = Student("Gowtham")
s2.greet()