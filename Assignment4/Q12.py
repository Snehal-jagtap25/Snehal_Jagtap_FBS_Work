start = int(input("Enter start: "))
end = int(input("Enter end: "))
for num in range(start, end+1):
    order = len(str(num))
    if sum(int(d)**order for d in str(num)) == num:
        print(num, end=" ")
