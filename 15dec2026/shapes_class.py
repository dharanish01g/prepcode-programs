class shapes:
    def __init__(self, c_radius, t_height, t_breath, r_width, r_height):
        self.c_radius = c_radius
        

    def circle(self):
        print(f"Area: {3.14 * self.c_radius * self.c_radius}")

    def triangle(self):
        pass

    def rectangle(self):
        pass
                        

s1 = shapes(10, 20, 25, 20, 30)
s1.circle()
