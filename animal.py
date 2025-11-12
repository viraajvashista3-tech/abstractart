#Write a program to implement abstraction on animal class (base class). The abstract method will be move will display what subclasses can do. Subclasses can be something like - Human, Dog.
from abc import ABC
class animal(ABC):
    def move(self):
        pass
class human(animal):
    def move(self):
        print("Humans can talk")
class snake(animal):
    def move(self):
        print("Snakes slither")
class dog(animal):
    def move(self):
        print("Mans best friend")
class lion(animal):
    def move(self):
        print("Big cat")
hum = human()
hum.move()
snak = snake()
snak.move()
do = dog()
do.move()
lio = lion()
lio.move()