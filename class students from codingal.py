class Fruits:
       def __init__(self , name, color):
              self.name = name 
              self.color = color

Apple  = Fruits  ("Apple" , "Green")
Mango  = Fruits  ("Mango" , "Yellow")

print(f"Hey , My name is {Apple.name} and my color is {Apple.color}")
print(f"Hey , My name is {Mango.name} and my color is {Mango.color}")