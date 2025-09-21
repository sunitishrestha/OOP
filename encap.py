class Dog:

    def __init__(self,name,bread,age):
        self.name=name
        self.bread=bread
        self.age=age  #private variable

    #     #if private make getter setter
    #     def get_name(self):
    #         return self.name
    #     def set_name(self,name):
    #         self.name=name
        
    #     def get_bread(self):
    #         return self.bread
    #     def set_bread(self,bread):
    #         self.bread=bread

    #     def get_age(self):
    #         return self.__age
    #     def set_age(self,age):
    #         self.__age=age          

    # def description(self):
    #     return f"{self.name} is a {self.bread} and is {self.__age} years old"
    

#for public only getter

    def get_name(self):
        return self.name
    def get_bread(self):
        return self.bread
    def get_age(self):
        return self.age
    
    def description(self):
        return f"{self.get_name()} is a {self.get_bread()} and is {self.get_age()} years old"
    
dog1=Dog("Tommy","Bulldog",5)
print(dog1.description())





        
