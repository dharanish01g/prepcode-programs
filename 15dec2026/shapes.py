class shapes:
    def __init__(self, radius, height, t_breadth, r_breadth, length, side):
        self.radius = radius
        self.height = height
        self.t_breadth = t_breadth
        self.r_breadth = r_breadth
        self.length = length
        self.side = side

    def circle(self):
        print(f"cir: {self.radius * self.radius * 3.14}")

    def triangle(self):
        print(f"tri: {self.height * self.t_breadth * 0.5}")

    def rectangle(self):
        print(f"rec: {self.r_breadth * self.length}")

    def square(self):
        print(f"squ: {self.side * self.side}")


s1 = shapes(5, 10, 15, 20, 25, 30)
s1.circle()
s1.triangle()
s1.rectangle()
s1.square()
