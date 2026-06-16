class Father:
    def Property(self):
        print("father owns flat")

class Mother:
    def Cooking(self):
        print("Mother cook well food")   

class Son(Father,Mother):
     def study(self):
        print("Child cook well food")

c =Son()
c.Cooking()
c.Property()
c.study() 