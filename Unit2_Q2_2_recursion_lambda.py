# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 2 | Question: 2.2

count = 0   # global variable: total operations


def fib(n):
    global count
    count += 1
    if n <= 1:
        return n
    return fib(n - 1) + fib(n - 2)


def fact(n):
    global count
    count += 1
    if n <= 1:
        return 1
    return n * fact(n - 1)


def list_sum(lst):
    global count
    count += 1
    if len(lst) == 0:
        return 0
    return lst[0] + list_sum(lst[1:])


def binary_search(lst, key, low, high):
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == key:
        return mid
    elif key < lst[mid]:
        return binary_search(lst, key, low, mid - 1)
    return binary_search(lst, key, mid + 1, high)


def greet(name, msg="Hello"):      # default argument
    local_var = "I am local"       # local variable
    print(msg, name)


while True:
    print("\n1. Recursion  2. Arguments & scope  3. Lambda/filter/map  0. Exit")
    ch = input("Choice: ")
    if ch == "1":
        n = int(input("Enter n: "))
        print("Fibonacci:", [fib(i) for i in range(n)])
        print("Factorial:", fact(n))
        lst = [1, 3, 5, 7, 9]
        print("Sum of", lst, "=", list_sum(lst))
        print("Index of 7:", binary_search(lst, 7, 0, len(lst) - 1))
    elif ch == "2":
        greet("Ravi")                    # default argument
        greet(msg="Namaste", name="Sita")  # keyword arguments
        print("Total recursive calls so far (global):", count)
    elif ch == "3":
        nums = [int(x) for x in input("Enter numbers with space: ").split()]
        positive = list(filter(lambda x: x >= 0, nums))
        evens = list(filter(lambda x: x % 2 == 0, positive))
        squares = list(map(lambda x: x * x, evens))
        discounted = list(map(lambda x: x * 0.9, evens))
        print("No negatives:", positive)
        print("Evens:", evens)
        print("Squares:", squares)
        print("10% discount:", discounted)
    elif ch == "0":
        break
    else:
        print("Wrong choice")
