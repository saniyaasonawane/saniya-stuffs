from collections import deque
import time

products = {}
product_codes = set()
orders = deque()
history = []
categories = {"Grocery": {}}

# Linked List
class Node:
    def _init_(self, code):
        self.code = code
        self.next = None

def add_product():
    code = input("Code: ")
    name = input("Name: ")
    qty = int(input("Quantity: "))
    cat = input("Category: ")

    if code in product_codes:
        print("Duplicate code!")
    elif not code or not name or not cat or qty < 0:
        print("Invalid input!")
    else:
        products[code] = [name, qty, cat]
        product_codes.add(code)
        categories["Grocery"].setdefault(cat, []).append(code)
        print("Product added!")

def display():
    for c, p in products.items():
        print(c, p)

def search():
    c = input("Enter code: ")
    if c in products:
        print(products[c])
        history.append(c)
    else:
        print("Product not found!")

def add_order():
    c = input("Enter code: ")
    if c not in products:
        print("Product not found!")
        return
    try:
        q = int(input("Quantity: "))
        if q <= 0 or q > products[c][1]:
            print("Invalid quantity or insufficient stock!")
        else:
            orders.append((c, q))
            print("Order added!")
    except ValueError:
        print("Invalid quantity!")

def process_order():
    if orders:
        c, q = orders.popleft()
        if products[c][1] >= q:
            products[c][1] -= q
            print("Order completed:", products[c][0])
        else:
            print("Insufficient stock!")
        print("Pending orders:", len(orders))
    else:
        print("No orders!")

def previous():
    if len(history) >= 2:
        history.pop()
        print("Previous:", products[history[-1]][0])
    else:
        print("No previous product!")

def linked_list():
    head = None
    tail = None

    for c in products:
        new = Node(c)
        if head is None:
            head = tail = new
        else:
            tail.next = new
            tail = new

    while head:
        print(products[head.code][0], end=" -> ")
        head = head.next
    print("None")

def show_categories():
    for cat, codes in categories["Grocery"].items():
        print(cat, [products[c][0] for c in codes])

def performance():
    for n in [100, 1000, 10000]:
        d = {i: i for i in range(n)}
        start = time.perf_counter()
        for _ in range(1000):
            d.get(n-1)
        print(n, "records:", time.perf_counter()-start)

# Main Menu
while True:
    print("""
1.Add Product
2.Display Products
3.Search Product
4.Add Order
5.Process Order
6.Pending Orders
7.Search History
8.Previous Product
9.Linked List
10.Categories
11.Performance Test
12.Exit
""")

    ch = input("Enter choice: ")

    if ch == "1": add_product()
    elif ch == "2": display()
    elif ch == "3": search()
    elif ch == "4": add_order()
    elif ch == "5": process_order()
    elif ch == "6": print(list(orders))
    elif ch == "7":
        for c in reversed(history):
            print(products[c][0])
    elif ch == "8": previous()
    elif ch == "9": linked_list()
    elif ch == "10": show_categories()
    elif ch == "11": performance()
    elif ch == "12":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")