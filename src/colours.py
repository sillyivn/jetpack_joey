class Person:
    def __init__(self, name, eye_colour, height):
        self.name = name
        self.eye_colour = eye_colour
        self.height = height
    
    def speak(self):
        print("hello, many name is", self.name)

ivan = Person("Ivan", "Brown", "5'10")

ivan.speak()

ben = Person("Ben", "Brown", "5'10")

ben.speak()