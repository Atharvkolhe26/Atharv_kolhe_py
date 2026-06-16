#inheritance

class Father:
    def Property(self):
        print("father owns flat")

    

class Son(Father):
     def bike(self):
        print("father owns flat")

s =Son()
s.bike
s.Property()
      