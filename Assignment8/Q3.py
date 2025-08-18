# (a) Sum of first n natural numbers: 1 + 2 + 3 + ... + n
def sum_natural(n):
    return n * (n + 1) // 2   # formula


# (b) Sum of factorials: 1! + 2! + 3! + ... + n!
def factorial(num):
    fact = 1
    for i in range(1, num + 1):
        fact *= i
    return fact

def sum_factorials(n):
    total = 0
    for i in range(1, n + 1):
        total += factorial(i)
    return total


# (c) Sum of powers: 1^1 + 2^2 + 3^3 + ... + n^n
def sum_powers(n):
    total = 0
    for i in range(1, n + 1):
        total += i ** i
    return total

n = int(input("Enter value of n: "))

print("a) Sum of 1 + 2 + ... + n =", sum_natural(n))
print("b) Sum of 1! + 2! + ... + n! =", sum_factorials(n))
print("c) Sum of 1^1 + 2^2 + ... + n^n =", sum_powers(n))
