# # fizBuzz problem

# class Solution:
#     def fizzBuzz(self, n: int) -> List[str]:
#         ans= []
#         for i in range(1, n+1):
#             if n%3 == 0 and  n%5 == 0:
#                 ans.append("fizzBuzz")

#             elif n%3 == 0:
#                 ans.append("fizz")

#             elif n%5 == 0:
#                 ans.append("Buzz")

#             else:
#                 ans.append(str(i))

#         return ans


import time
start = time.time()
for i in range(1,101):
    print(i)

print(time.time() - start)