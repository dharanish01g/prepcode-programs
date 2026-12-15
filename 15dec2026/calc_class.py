class Calc:
    def __init__(self,a,b):
        self.a = a
        self.b = b
    def addition(self):
        print(f"addition: {self.a + self.b}")
    def substraction(self):
        print(f"substraction: {self.a - self.b}")
    def multiplication(self):
        print(f"multiplication:{self.a * self.b}")
    def division(self):
        print(f"division{self.a / self.b}")
s1 = Calc(20,10)
s1.addition()
s1.substraction()
s1.multiplication()
s1.division()
    