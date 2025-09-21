from parent import Dog,Friendly # Importing the Parent class

class Labrador(Dog):  # Child class inheriting from Dog (Parent class)
     def sound(self):
         print("Labrador woofs")

class GuideDog(Labrador):
    def guide(self):
        print(f"{self.name} Guides the way!")

# Multiple Inheritance
class GoldenRetriever(Dog, Friendly):
    def sound(self):
        print("Golden Retriever Barks")