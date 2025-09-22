import math
# *args → collects extra values into a tuple.
# **kwargs → collects extra named arguments into a dictionary.


class calculator:
    def add(self,*args):
        return sum(args)
    
    def subtract(self,*args):
        if not args:
            return 0
        result=args[0]
        for num in args:
         result=result-num
        return result
    
    def multiply(self,*args):
       result=1
       for num in args:
          result*=num
          return result
       
    def divide(self,*args):
       if not args:
          return None
       result=args[0]
       for num in args[1:]:
          if num == 0:
             return "Error: Division by zero"
          result/= num 
          return result 
       
    def mod(self,*args):
       if not args:
          return None
       result = args[0]
       for num in args[1:]:
            if num == 0:
                return "Error: Modulus by zero"
            result %= num
       return result
    
cal=calculator()
print(cal.add(1,2,3,4))          # Output: 10
print(cal.subtract(10,5,2))      # Output: 3
print(cal.multiply(2,3,4))       # Output: 24   
print(cal.divide(20,2,2))        # Output: 5.0
print(cal.mod(20,3,2))           # Output: 1


         
       


