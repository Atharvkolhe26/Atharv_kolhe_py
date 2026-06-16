# Create a list of 5 fruits:
# ["apple", "banana", "mango", 
#  "orange", "grapes"]

# Do these operations:
# 1. Print first 3 fruits
# 2. Add "pineapple" at end
# 3. Remove "banana"
# 4. Print final list

list = ["apple", "banana", "mango","orange", "grapes"]
print(list[0:3])
list.append("pineapple")
print(list)

list.remove("banana")
print(list)