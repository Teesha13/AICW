# what is Function?
# A function is a block of code that runs only when it is called.

# why use function?

# 1. Avoid repetition code
# 2. Makes program clean & organised.
# 3. easy to debug and reuse

#syntax
# def function_name():
    #code to execute

#example:
# def greet():
#     print("hello students")

# greet() #calling the function
# -------------------------------------------------------------------------------------
# function with parameters:
# used to pass values

# def greet (name="student"):
#     print(f"hello {name}")

# greet()
# greet("shreyarth")
# greet("AICW")

#----------------------------------------------------------------------

# function with return type:
#used when we want to send result back 

# def add (a,b):
#     return a+b

# result = add(2,3)
# print(result)

#-----------------------------------------------------------------------

# Task 2:
# Create a function to check if a number is even or odd
# Hint: Use modulus operator %

def check_even_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

# Take input from user
num = int(input("Enter a number: "))

# Call function with user input
result = check_even_odd(num)

# Display result
print("The number is:", result)

print("--------------------------------------------------------------")

#Task 3:
#create a function to find factorial of a number
#Hint: Use a loop or recursion
# input n = 5


# Take input from user
n = int(input("Enter a number: "))

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

# Call function with user input
result = factorial(n)

# Display result
print("The factorial of", n, "is:", result)
