# Name: <Your Name> | Roll No: <Your Roll No> | Unit: 2 | Question: 2.3
import math


class NegativeSqrtError(Exception):
    pass


history = []

while True:
    print("\n1.Add 2.Sub 3.Mul 4.Div 5.Power 6.Sqrt 7.Log 8.Sin 9.Cos 0.Exit")
    ch = input("Choice: ")
    if ch == "0":
        break
    try:
        a = float(input("Enter number: "))
        if ch in ["1", "2", "3", "4", "5"]:
            b = float(input("Enter second number: "))
        if ch == "1":
            result = a + b
        elif ch == "2":
            result = a - b
        elif ch == "3":
            result = a * b
        elif ch == "4":
            result = a / b
        elif ch == "5":
            result = math.pow(a, b)
        elif ch == "6":
            if a < 0:
                raise NegativeSqrtError("Square root of negative number")
            result = math.sqrt(a)
        elif ch == "7":
            result = math.log(a)
        elif ch == "8":
            result = math.sin(math.radians(a))
        elif ch == "9":
            result = math.cos(math.radians(a))
        else:
            print("Wrong choice")
            continue
    except ValueError:
        print("Error: invalid input")
    except ZeroDivisionError:
        print("Error: cannot divide by zero")
    except OverflowError:
        print("Error: number too big")
    except NegativeSqrtError as e:
        print("Error:", e)
    else:
        print("Result =", result)
        history.append("choice " + ch + " -> " + str(result))
    finally:
        print("Audit: calculations done so far =", len(history))

print("\nHistory:")
for h in history:
    print(h)
