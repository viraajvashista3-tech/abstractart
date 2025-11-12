from abc import ABC
class employee(ABC):
    def persdetails(self):
        pass
    def workdets(self):
        pass
class first(employee):
    def persdetails(self):
        print("He is called Viraaj, he is 13")
    def workdets(self):
        print("He does not work, he lives off of benfits")
viraaj = first()
viraaj.persdetails()
viraaj.workdets()