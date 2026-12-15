class shapes:
    def __init__(self, c_radius, t_height, t_breath, r_width, r_height):
        self.c_radius = c_radius
        self.t_height = t_height
        self.t_breath = t_breath
        self.r_width = r_width
        self.r_height = r_height

    def circle(self):
        print(f"Area: {3.14 * self.c_radius * self.c_radius}")

    def triangle(self):
        print(f"area: {0.5 * self.t_height * self.t_breath}" )

    def rectangle(self):
        print(f"Area: {self.r_width * self.r_height}")
                        

s1 = shapes(10, 20, 25, 20, 30)
s1.circle()
s1.triangle()
s1.rectangle()