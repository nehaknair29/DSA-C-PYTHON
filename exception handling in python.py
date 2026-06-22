#exception handling in python
try:
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    result = num1 / num2
    print(f"The result of {num1} divided by {num2} is: {result}")
except ZeroDivisionError:
    print("Error: You cannot divide by zero.")
except ValueError:
    print("Error: Please enter valid integers.")
 
#try-except-finally clause
def divide_numbers():
    try:
        num1 = int(input("Enter first number: "))
        num2 = int(input("Enter second number: "))
        result = num1 / num2
        print(f"The result of {num1} divided by {num2} is: {result}")
        return 1
    except ZeroDivisionError:
        print("Error: You cannot divide by zero.")
        return 0
    except ValueError:
        print("Error: Please enter valid integers.")
        return 0
    finally:
        print("This block will always execute, regardless of whether an exception occurred or not.")
divide_numbers()

def func1():
    try:
        l =[1, 5, 6, 7]
        i=int(input("Enter an index: "))
        print(l[i])
        return 1
    except IndexError:
        print("Error: Index out of range.")
        return 0
    finally:
        print("This block will always execute, regardless of whether an exception occurred or not.")
x = func1()
print(x)