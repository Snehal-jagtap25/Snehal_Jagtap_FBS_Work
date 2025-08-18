#  8c: Geometric series sum
n = int(input("Enter n: "))
total = 0
term = 1
for i in range(n):
    total += term
    term *= 2
print("Geometric sum =", total)
