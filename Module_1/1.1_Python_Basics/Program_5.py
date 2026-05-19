## 5. Write a program that takes coefficients of a quadratic equation as input 
# and solves for the roots. Handle both real and complex roots.

print("**** Calculating the Coefficients of the Quadratic Equation ****")
a = int(input("Enter (a) the Coefficient of x^2: "))
b = int(input("Enter (b) the Coefficient of x: "))
c = int(input("Enter (c) the Constant: "))
print(f"The Equation is : ({a})x^2 + ({b})x + ({c}) = 0")
root1 = ((-b) + (((b ** 2) - 4*a*c) ** 0.5)) / 2*a
root2 = ((-b) - (((b ** 2) - 4*a*c) ** 0.5)) / 2*a
print(f"The Roots are : {root1}, {root2}")