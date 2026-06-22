#custom error

a = int(input("Enter a number between 1 and 10: "))
if a < 1 or a > 10:
    raise ValueError("Number should be between 1 and 10.")    
print("You entered:", a)

#defining a custom exception
class InvalidAgeError(Exception):
    pass
def check_age(age):
    if age < 0 or age > 120:
        raise InvalidAgeError("Age should be between 0 and 120.")
    print("Valid age:", age)
try:
    age = int(input("Enter your age: "))
    check_age(age)
except InvalidAgeError as e:
    print("Invalid age error:", e)
