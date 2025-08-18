#  Percentage calculation for multiple students
num_students = int(input("Enter number of students: "))
percentages = []

for i in range(num_students):
    print(f"\nEnter marks for Student {i+1}:")
    total = 0
    for j in range(5):
        marks = int(input(f"  Subject {j+1} marks: "))
        total += marks
    percentage = (total * 100) // 500
    percentages.append(percentage)

print("\nPercentages of students:")
for idx, perc in enumerate(percentages, start=1):
    print(f"Student {idx}: {perc}%")

average_percentage = sum(percentages) // num_students
print(f"\nAverage Percentage: {average_percentage}%")
