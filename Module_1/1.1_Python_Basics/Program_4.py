## 4. Develop a Python script that calculates and 
# prints the result of raising a user-input base to a user-input exponent 
# without using the ** operator.

base = float(input("Enter the Base: "))
exponent = int(input("Enter the Exponent: "))

# Actual answer
# print(base ** exponent)

res = 1
for i in range(exponent):
  res = res * base
print(res)