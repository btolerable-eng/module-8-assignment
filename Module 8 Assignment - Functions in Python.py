# Define the function
def greater_than(x, y):
    if x > y:
        return True
    else:
        return False

# Main program
a = 2
b = 3

result = greater_than(a, b)

print(f"The statement {a} is greater than {b} is {result}")

# Test with different values
a = 10
b = 6

result = greater_than(a, b)

print(f"The statement {a} is greater than {b} is {result}")
