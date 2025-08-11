n = int(input("Enter number: "))
def factorial(x):
    fact = 1
    for i in range(1, x+1):
        fact *= i
    return fact

sum_fact = sum(factorial(int(d)) for d in str(n))

if sum_fact == n:
    print(n, "is a Strong Number")
else:
    print(n, "is not a Strong Number")
