class Dog:
    def __init__(self,name):
        self.name= name

    def display_name(self):
        return f"Dog name is {self.name}"
    
class Friendly:
    def greef(self):
        print("Hello, friend!")