def factorial(n):

    fact = 1

    for i in range(1, n + 1):
        fact *= i

    return fact

import factorial

n = int(input("Enter n: "))
r = int(input("Enter r: "))

result = factorial(n) // (
    factorial(r) *
    factorial(n-r)
)

print("Binomial Coefficient =", result)