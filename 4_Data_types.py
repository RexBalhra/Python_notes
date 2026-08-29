####--- Data Types ---####
### In Python, data types are used to define the type of data that a variable can hold.
#--Note-- In Python, you can also use the type() function to check the data type of a variable.
### The following are the most commonly used data types in Python:

## 1. Numeric Data Types:
# int: Integer numbers
Integer = 1000
print(type(Integer))            #--Integer

# float: Floating-point numbers
Float = 3.14
print(type(Float))              #--Float

# complex: Complex numbers
Complex = 1+2j
print(type(Complex))            #--Complex


## 2. Sequence Data Types:

# list: List data type
List = [1, 2, 3, 4, 5]
print(type(List))               #--List

# tuple: Tuple data type
Tuple = (1, 2, 3, 4, 5)
print(type(Tuple))              #--Tuple

##3. Text Data Type:
# str: String data type
String = "Adios Amigo"
print(type(String))             #--String

##4. Mapping Data Types:
# dict: Dictionary data type 
Dictionary = {"Name": "Griffith", "Age": 24, "Event": "Eclipse"}
print(type(Dictionary))          #--Dictionary

##5. Set Data Types:
# set: set data type
Set = {11,22,33,44,55,55,44,33,22,11}
print(type(Set))                 #--Set

# frozenset: frozenset data type
FrozenSet = frozenset({11,22,33,44,55,55,44,33,22,11})
print(type(FrozenSet))           #--frozenset

##6. Boolean Data Type:
# bool: Boolean data type
Boolean = True
print(type(Boolean))             #--Boolean

##7. Binary Data Types:
# bytes: bytes data type
Bytes = bytes([65,66,67])
print(type(Bytes))               #--Bytes

# bytearray: bytearray data type
ByteArray = bytearray(([65,66,67]))              
print(type(ByteArray))           #--Bytearray

# memoryview: memoryview data type
MemoryView = memoryview(bytes([65,66,67]))                 
print(type(MemoryView))          #--Memoryview

##8. None Data Type:
# None: None data type
A = None
print(type(A))                   #--NoneType
