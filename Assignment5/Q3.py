#  Ticket calculation based on age
num_passengers = int(input("Enter number of passengers: "))
ticket_price = int(input("Enter price per ticket: "))
total_amount = 0

for i in range(num_passengers):
    age = int(input(f"Enter age of passenger {i+1}: "))
    if age < 12:
        total_amount += (ticket_price * 70) // 100  
    elif age > 59:
        total_amount += (ticket_price * 50) // 100
    else:
        total_amount += ticket_price

print(f"\nTotal amount for all passengers: {total_amount}")
