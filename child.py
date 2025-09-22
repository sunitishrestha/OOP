from parent import Dog # Importing the Parent class

class Labrador(Dog):  # Child class inheriting from Dog (Parent class)
     def __init__(self, name, age, address, color):
         super().__init__(name, age, address)  # Calling the parent class constructor
         self.color = color

     def display_info(self):
                print(f"color of dog is {self.color}")




