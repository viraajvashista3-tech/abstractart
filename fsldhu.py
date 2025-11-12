class cat:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def info(self):
        print("This animal is a",self.name,". This animal is",self.age,"years old.")
    def sound(self):
        print("Cats meow")

class dog:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def info(self):
        print("This animal is a",self.name,". This animal is",self.age,"years old.")
    def sound(self):
        print("Dogs bark")
ca = cat("Cat",6)
do = dog("Dog",5)
for x in (ca,do):
    x.info()
    x.sound()