#Write a program to create two classes for two different countries that consist of three methods to display the following information of respective country - capital, language and type of continent. Then, use Polymorphism to create a common interface for both classes.
class uk:
    def capital(self):
        print("The capital of the UK is London")
    def lang(self):
        print("The official language is English")
    def cont(self):
        print("The UK is part of Europe")
class india:
    def capital(self):
        print("The capital of the India is New Delhi")
    def lang(self):
        print("The official language is Hindi")
    def cont(self):
        print("India is part of Asia")
eng = uk()
ind = india()
for x in (eng,ind):
    x.capital()
    x.lang()
    x.cont()