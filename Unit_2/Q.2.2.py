# Name: Anugya Bose
# ERP: RU-26-02330
# Unit: 2
# Question: 2.2

total_operations = 0   # global variable


# ---------- (a) recursive functions ----------
def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def list_sum(lst):
    if len(lst) == 0:
        return 0
    return lst[0] + list_sum(lst[1:])


def binary_search(lst, target, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    elif lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    else:
        return binary_search(lst, target, low, mid - 1)


# ---------- (b) arguments and scope ----------
def final_price(price, discount=10, tax=5):
    # discount and tax are default arguments
    after_discount = price - price * discount / 100
    return after_discount + after_discount * tax / 100


def count_operation():
    global total_operations      # use the global variable
    local_count = 1              # local variable, only exists inside this function
    total_operations = total_operations + local_count


# ---------- main menu ----------
while True:
    print("\n----- MENU -----")
    print("1. Recursive functions")
    print("2. Arguments and scope")
    print("3. Data pipeline (lambda, filter, map)")
    print("4. Exit")
    choice = input("Enter choice: ")

    if choice == "1":
        n = int(input("Enter a number: "))
        print("Fibonacci series:", end=" ")
        for i in range(n):
            print(fibonacci(i), end=" ")
        print()
        print("Factorial of", n, "=", factorial(n))

        nums = input("Enter a list of numbers (space separated): ").split()
        lst = []
        for x in nums:
            lst.append(int(x))
        print("Sum of list:", list_sum(lst))

        lst.sort()
        target = int(input("Enter number to search: "))
        pos = binary_search(lst, target, 0, len(lst) - 1)
        if pos == -1:
            print("Not found in", lst)
        else:
            print("Found at index", pos, "in sorted list", lst)
        count_operation()

    elif choice == "2":
        price = float(input("Enter price: "))
        print("Default discount and tax:", final_price(price))
        print("Keyword arguments:", final_price(price, tax=18, discount=20))
        count_operation()
        count_operation()
        print("Total operations executed (global):", total_operations)
        # local_count is not available here, it only exists inside the function

    elif choice == "3":
        nums = input("Enter numbers (space separated, include some negatives): ").split()
        data = []
        for x in nums:
            data.append(int(x))

        positive = list(filter(lambda x: x >= 0, data))       # remove negatives
        evens = list(filter(lambda x: x % 2 == 0, positive))  # only even numbers
        discounted = list(map(lambda x: x * 0.9, positive))   # 10% discount
        squared = list(map(lambda x: x ** 2, evens))          # square the evens

        print("Original:", data)
        print("After removing negatives:", positive)
        print("Even numbers:", evens)
        print("Discounted values:", discounted)
        print("Squares of evens:", squared)
        count_operation()

    elif choice == "4":
        print("Total operations executed:", total_operations)
        print("Bye!")
        break

    else:
        print("Invalid choice")