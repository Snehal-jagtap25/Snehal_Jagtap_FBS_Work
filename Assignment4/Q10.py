n = int(input("Enter number: "))
sum_divisors = sum(i for i in range(1, n) if n % i == 0)
if sum_divisors == n:
    print(n, "is a Perfect Number")
else:
    print(n, "is not a Perfect Number")
