###--- Creating Variables in Python ---###

X = 100           #-- X is a variable of type int
Y = "ABCDE"         #-- Y is a variable of type string
print(X , Y)      #-- Printing the values of X and Y


####--- Variable Naming Rules in Python ---###
# Rules for Python variables:

#--A variable name must start with a letter or the underscore character
#--A variable name cannot start with a number
#--A variable name can only contain alpha-numeric characters and underscores (A-z, 0-9, and _ )
#--Variable names are case-sensitive (age, Age and AGE are three different variables)
#--A variable name cannot be any of the Python keywords.


####--- Multi Words Variable Names ---###
# Variable names with more than one word can be difficult to read.

# There are several techniques you can use to make them more readable:

#--Camel Case
# Each word, except the first, starts with a capital letter:
helloThere = 1000

#--Pascal Case
# Each word starts with a capital letter:
HelloThere = 1000

#--Snake Case
# Each word is separated by an underscore character:
hello_there = 1000

# Since the values of all 3 cases are same but the variable names are different, 
# we can print them to see the difference.
print(helloThere)
print(HelloThere)
print(hello_there)


###-- Assigning Multiple Values to Multiple Variables --###

## Many Values to Multiple Variables
x, y, z = "Apple", "Avacado", "Banana"
print(x)
print(y)
print(z)

## One Value to Multiple Variables
x = y = z = "BMW M5 competition"
print(x)
print(y)
print(z)

## Unpacking a Collection ##
fruits = ["Car", "Truck", "Bus"]
x, y, z = fruits
print(x)
print(y)
print(z)

###-- Output Variables ---###
# The Python print() function is often used to output variables.
Message = "Python is a programming language"
print("Received Message is: " + Message)

# In the print() function, you output multiple variables, separated by a comma:
X = 100
Y = "ABC"
Z = 3.14
print(X, Y, Z)

# You can also use the + operator to output multiple variables:
FirstName = "Alpha "
MiddleName = "Beta "
LastName = "Gamma "
print(FirstName + MiddleName + LastName)

# You can use the + operator to output multiple variables, but you cannot use it to combine strings and numbers:
# print(FirstName + X)  # This will give an error because you cannot combine a string and an integer using the + operator.  
# You can use the str() function to convert the integer to a string before combining it with the + operator:
print(FirstName + str(X))  # This will work because we are converting the integer to a string before combining it with the + operator.


###--- Global Variables ---###
# A variable declared outside of a function is called a global variable and can be accessed by anyone, both inside and outside of functions.
# Example of a global variable:
Global_Variable = "Bonjour"
print(Global_Variable)  # This will print the value of the global variable

def my_function():
    print("Global Variable inside function: " + Global_Variable)  # This will also print the value of the global variable
my_function()  # Calling the function to see the output of the global variable inside the function

####--- Local Variables ---###
# A variable declared inside a function is called a local variable and can only be accessed inside that function.
def my_function():
    Local_Variable = "Hello"
    print("Local Variable inside function: " + Local_Variable)  # This will print the value of the local variable
my_function()  # Calling the function to see the output of the local variable inside the function
# print("Local Variable outside function: " + Local_Variable)  # This will give an error because the local variable is not accessible outside the function
# You can also have a local variable with the same name as a global variable. The local variable will override the global variable inside the function. 

###-- Global Keyword ---###
# The global keyword is used to create a global variable inside a function. If you use the global keyword, the variable belongs to the global scope.
# Example of using the global keyword:
def my_function():
    global Japan # This will create a global variable inside the function
    Japan = "Aarigato"
my_function()  # Calling the function to create the global variable
print(Japan)  # This will print the value of the global variable created inside the function

