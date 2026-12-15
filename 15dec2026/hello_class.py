class Student:
    def __init__(self, name, m1, m2, m3):
        self.name = name
        self.m1 = m1
        self.m2 = m2
        self.m3 = m3

    def greet(self):
        print(f"Hello, {self.name}")

    def percent(self):
        print(f"Name: {self.name} \nPercentage: {(self.m1 + self.m2 + self.m3)/3} ")

s1 = Student("Dharani", 77, 69, 56)
s2 = Student("Gowtham", 55, 97, 66)
s1.percent()