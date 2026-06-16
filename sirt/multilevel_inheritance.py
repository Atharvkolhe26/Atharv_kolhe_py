class Grandfather:
    def money(self):
        print("Grandfather ownd 1000 money")

class Father(Grandfather):
    def car(self):
        print("owns Bmw")
        
class Son(Father):
    def bike(self):
        print("ninja")

s = Son()
s.money()
s.car()

