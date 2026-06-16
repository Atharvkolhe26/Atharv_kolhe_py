# Here are some NumPy practice questions arranged from easy to slightly challenging.

# Level 1: Basics

# Q1. Create an array

# Create a NumPy array containing:

# [10, 20, 30, 40, 50]
# Print the array.
import numpy as np
arr = np.array([10,20,30,40,50])
print(arr)


# ⸻

# Q2. Access Elements

# Using:

# arr = np.array([5, 10, 15, 20, 25])

# Print:

# * First element
# * Last element
# * Third element
arr = np.array([5, 10, 15, 20, 25])
print(arr[1])
print(arr[2])
print(arr[-1])

# Q3. Modify Elements

# Using:

# arr = np.array([1, 2, 3, 4, 5])

# Change 3 to 100.
arr3 = np.array([1, 2, 3, 4, 5])
arr3[2] = 100
print(arr3)

# Q4. Array Length

# Print the number of elements in:

# arr = np.array([11, 22, 33, 44, 55])

arr = np.array([11, 22, 33, 44, 55])
print(len(arr))

# Level 2: Mathematical Operations

# Q5. Add 10

# Using:

# arr = np.array([1, 2, 3, 4, 5])

# Add 10 to every element.

# Expected:

# [11 12 13 14 15]

# ⸻

# Q6. Multiply

# Multiply every element by 5.

# arr = np.array([2, 4, 6, 8])

# ⸻

# Q7. Square Numbers

# Convert:

# [1, 2, 3, 4, 5]

# into:

# [1, 4, 9, 16, 25]

# ⸻

# Level 3: Statistics

# Q8. Find Sum

# marks = np.array([80, 70, 90, 60, 85])

# Find total marks.

# ⸻

# Q9. Find Average

# Using same array, find average marks.

# ⸻

# Q10. Highest and Lowest

# Find:

# * Maximum
# * Minimum

# from:

# [45, 90, 23, 67, 88]

# ⸻

# Level 4: Array Creation

# Q11. Zeros Array

# Create an array containing 10 zeros.

# ⸻

# Q12. Ones Array

# Create an array containing 8 ones.
arr = np.ones(8)
print(arr)


# Q13. Range

# Create:

# [1 2 3 4 5 6 7 8 9 10]

# using NumPy.

arr = np.array(range(1,11))
print(arr)
# Q14. Even Numbers

# Create:

# [2 4 6 8 10 12 14 16 18 20]

# using arange().

arr = np.arange(2, 21,2)
print(arr)
# Level 5: 2D Arrays

# Q15. Create Matrix

# Create:

# [[1 2]
#  [3 4]]

# ⸻

# Q16. Access Element

# Using:

# arr = np.array([
#     [10,20,30],
#     [40,50,60]
# ])

# Print:

# * 20
# * 60

# ⸻

# Q17. Shape

# Find shape of:

# arr = np.array([
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ])

# ⸻

# Level 6: Real-Life Student Marks

# Q18.

# marks = np.array([78, 85, 92, 67, 88])

# Find:

# * Total marks
# * Average marks
# * Highest marks
# * Lowest marks

# ⸻

# Q19.

# Add 5 grace marks to every student.

# Expected:

# [83 90 97 72 93]

# ⸻

# Q20.

# Print only students who scored more than 80.

# Hint:

# marks > 80

# ⸻

# Mini Project

# Student Result Analyzer

# marks = np.array([78, 85, 92, 67, 88, 95, 72])

# Display:

# Total Marks:
# Average:
# Highest:
# Lowest:
# Students above 80:

# ⸻

# Bonus Challenge

# Without using loops:

# Convert

# [10, 20, 30, 40, 50]

# into

# [20, 40, 60, 80, 100]

# and then find the average of the new array.