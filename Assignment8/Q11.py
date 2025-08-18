def count_digits(num):
    return len(str(num))

def is_armstrong(num):
    n = count_digits(num)
    total = 0
    temp = num
    while temp > 0:
        digit = temp % 10
        total += digit ** n
        temp //= 10
    return total == num

n = int(input("Enter a number: "))
if is_armstrong(n):
    print(n, "is an Armstrong Number")
else:
    print(n, "is NOT an Armstrong Number")
