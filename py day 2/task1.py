class dog:
    def Sound(self):
        print("Dog says Woof!")

class cat:
    def Sound(self):
        print("Cat says Meow!")

class duck:
    def Sound(self):
        print("Duck says Quack!")

d = dog()
d.Sound()
c  = cat()
c.Sound()
du = duck()
du.Sound()
# Task 1 — Polymorphism 🎯

# Create 3 classes:
# - Dog   → sound() → "Dog says Woof!"
# - Cat   → sound() → "Cat says Meow!"
# - Duck  → sound() → "Duck says Quack!"

# Create objects of all 3
# Call sound() on each