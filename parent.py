class Dog:
    def __init__(self,name,age,address):
        self.name= name
        self.age= age
        self.address= address

    def display_name(self):
        print(f"Dog name is {self.name} whose age is {self.age} lives in  {self.address}")
    
