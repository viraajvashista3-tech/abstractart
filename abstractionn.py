from abc import ABC
#Write a program to create a base class that consists of two functions - one to display a value, and another function is an abstract method. Next, create a subclass that consists of a method similar to the abstract method. Finally, showcase how Abstraction is being implemented in this example.
class abstract(ABC):
    def show(self,x):
        print("The value is",x)
    def abstracter(self):
        pass
class abst(abstract):
    def abstracter(self):
        print("Hi, this is abstract art")
obj = abst()
obj.show(5)
obj.abstracter()