def sum_of_odd(n):
    total = 0
    for i in range(1, n+1, 2):   
        total += i
    return total

n = int(input("Enter value of n: "))
print("Sum of all odd numbers between 1 and", n, "=", sum_of_odd(n))
