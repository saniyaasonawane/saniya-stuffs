# College Canteen Order Queue
# Name: Sania
# Roll No: 51


orders = []

n = int(input("Enter number of orders: "))

for i in range(n):
    order = input("Enter food order: ")

    if order.isdigit():
        
        print("Invalid Order! Please enter food name.")
    else:
        orders.append(order)

if len(orders) > 0:
    completed = orders.pop(0)
    print("Completed Order:", completed)
else:
    print("No orders available")

print("Remaining Orders:", orders)
