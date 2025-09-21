class Smartphone:
    #when object is created then construction is called automatically

    def __init__(self,devices,brand):
        self.devices=devices
        self.brand=brand

    def description(self):
        return f"This is a {self.devices} from {self.brand}"
    
    #obj creation of class
classObj = Smartphone("Smartphone","Apple" )
print(classObj.description())
