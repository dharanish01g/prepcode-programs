class Student:
    def __init__(self, name, sub1, sub2, sub3):
        self.name = name
        self.sub1 = sub1
        self.sub2 = sub2
        self.sub3 = sub3
    
    def hello(self):
        print(f"Hello, {self.name}")
    
    def percentage(self):
        print(f"Percent: {(self.sub1 + self.sub2 + self.sub3)/3}%")
    
s1 = Student("Arun", 77, 89, 83)
s1.hello()
s1.percentage()