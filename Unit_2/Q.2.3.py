# Name: Anugya Bose
# ERP: RU-26-02330
# Unit: 2
# Question: 2.3

import math


# custom exception
class NegativeSqrtError(Exception):
    pass


def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b          # ZeroDivisionError if b is 0

def power(a, b):
    return math.pow(a, b)   # OverflowError for very big values

def square_root(a):
    if a < 0:
        raise NegativeSqrtError("Cannot take square root of a negative number")
    return math.sqrt(a)

def logarithm(a):
    return math.log(a)      # ValueError if a <= 0

def sine(a):
    return math.sin(math.radians(a))

def cosine(a):
    return math.cos(math.radians(a))

def tangent(a):
    return math.tan(math.radians(a))


history = []

while True:
    print("\n1.Add 2.Subtract 3.Multiply 4.Divide 5.Power")
    print("6.Square root 7.Log 8.Sin 9.Cos 10.Tan 11.History 0.Exit")
    choice = input("Enter choice: ")

    if choice == "0":
        print("Bye!")
        break

    if choice == "11":
        print("----- HISTORY -----")
        for h in history:
            print(h)
        continue

    try:
        if choice in ["1", "2", "3", "4", "5"]:
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            if choice == "1":
                result = add(a, b)
                expr = str(a) + " + " + str(b)
            elif choice == "2":
                result = subtract(a, b)
                expr = str(a) + " - " + str(b)
            elif choice == "3":
                result = multiply(a, b)
                expr = str(a) + " * " + str(b)
            elif choice == "4":
                result = divide(a, b)
                expr = str(a) + " / " + str(b)
            else:
                result = power(a, b)
                expr = str(a) + " ^ " + str(b)
        elif choice in ["6", "7", "8", "9", "10"]:
            a = float(input("Enter number (angle in degrees for trig): "))
            if choice == "6":
                result = square_root(a)
                expr = "sqrt(" + str(a) + ")"
            elif choice == "7":
                result = logarithm(a)
                expr = "log(" + str(a) + ")"
            elif choice == "8":
                result = sine(a)
                expr = "sin(" + str(a) + ")"
            elif choice == "9":
                result = cosine(a)
                expr = "cos(" + str(a) + ")"
            else:
                result = tangent(a)
                expr = "tan(" + str(a) + ")"
        else:
            print("Invalid choice")
            continue

    except ValueError:
        print("Error: invalid input (enter numbers only, log needs a positive number)")
    except ZeroDivisionError:
        print("Error: cannot divide by zero")
    except OverflowError:
        print("Error: result is too large")
    except NegativeSqrtError as e:
        print("Error:", e)
    else:
        print("Result:", result)
        history.append(expr + " = " + str(result))
    finally:
        print("[Audit] Valid calculations so far:", len(history))