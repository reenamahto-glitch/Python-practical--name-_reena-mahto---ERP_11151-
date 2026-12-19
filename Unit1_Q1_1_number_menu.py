# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 1 | Question: 1.1

while True:
    print("\n1. Prime factors & prime check")
    print("2. Armstrong & Palindrome")
    print("3. GCD & LCM")
    print("4. Pyramid pattern")
    print("5. Future option")
    print("0. Exit")
    choice = input("Enter choice: ")

    if choice not in ["0", "1", "2", "3", "4", "5"]:
        print("Wrong choice, try again")
        continue

    if choice == "0":
        print("Bye!")
        break

    elif choice == "1":
        n = int(input("Enter number: "))
        # prime check
        prime = n > 1
        for i in range(2, n):
            if n % i == 0:
                prime = False
                break
        print("Prime" if prime else "Not prime")
        # prime factors
        factors = []
        d = 2
        temp = n
        while temp > 1:
            if temp % d == 0:
                factors.append(d)
                temp = temp // d
            else:
                d += 1
        print("Prime factors:", factors)

    elif choice == "2":
        n = int(input("Enter number: "))
        digits = str(n)
        total = 0
        for d in digits:
            total += int(d) ** len(digits)
        print("Armstrong" if total == n else "Not Armstrong")
        print("Palindrome" if digits == digits[::-1] else "Not Palindrome")

    elif choice == "3":
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))
        x, y = a, b
        while y != 0:
            x, y = y, x % y
        print("GCD =", x)
        print("LCM =", (a * b) // x)

    elif choice == "4":
        rows = int(input("Enter rows: "))
        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == "5":
        pass   # placeholder for future option
