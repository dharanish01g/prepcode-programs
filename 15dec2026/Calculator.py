class calculator:
    def __init__(self, num1, num2):
        self.num1 = num1
        self.num2 = num2

    def addition(self):
        print(f"add: {self.num1 + self.num2}")

    def subtraction(self):
        print(f"sub: {self.num1 - self.num2}")

    def multiplication(self):
        print(f"mul: {self.num1 * self.num2}")

    def division(self):
        print(f"div: {self.num1 / self.num2}")


s1 = calculator(29, 13)
s1.addition()
s1.subtraction()
s1.multiplication()
s1.division()