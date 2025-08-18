# Program 8e: Alternating fraction series
x = int(input("Enter x: "))
n = int(input("Enter number of terms: "))
total = 0
sign = 1
denominator = 1

for i in range(1, n+1):
    total += sign * (x ** i) // denominator
    sign *= -1
    denominator += 2

print("Sum =", total)
