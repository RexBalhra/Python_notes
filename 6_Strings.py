####---Strings in Python---####
### A string is a sequence of characters enclosed in either single quotes (' ') or double quotes (" ").
### 'hello' and "hello" are both strings in Python and mean the Same.
### Strings are declared by using the str() function or by enclosing the characters in single or double quotes.

String = str("Hello World!")
print(String)  # This will print the string "Hello World"
print(type(String))  # This will print the type of the variable String.

A = str('Hello Punit!') # This will also create a string using single quotes.
B = str("Hello Punit!") # This will also create a string using double quotes.
C = str('''Hello Punit!''') # This will also create a string using triple quotes.
D = str("""Hello Punit!""") # This will also create a string using triple quotes.
print (A, B, C, D) # This will print all the strings A, B, C, and D.

# Like many other popular programming languages, strings in Python are arrays of unicode characters.
# Since Python does not have a character data type, a single character is simply a string with a length of 1.
# For example, the string "Hello" is an array of 5 characters: 'H', 'e', 'l', 'l', 'o'.
A_string = "Hello"
print(A_string[0]) # This will print the first character of the string "Hello", which is 'H'.

## Strings are immutable, which means that once a string is created, it cannot be changed.
# For example, if you try to change the first character of the string "Hello" to 'J', you will get an error.

# Slices in Python are used to extract a portion of a string. The syntax for slicing is: string[start:end:step] 
# The start index is inclusive, the end index is exclusive, and the step is optional.
B_string = "Hello World!"
print(B_string[0:5]) # This will print the first 5 characters of the string "Hello World!", which is 'Hello'.
print(B_string[6:12]) # This will print the characters from index 6 to index 12 of the string "Hello World!", which is 'World!'.
print(B_string[0:5]) # This will print the first 5 five characters of the string "Hello World!", which is 'Hello'.
print(B_string[0:12:2]) # This will print every second character from index 0 to index 12 of the string "Hello World!", which is "Hlo wrd".

# Negative indexing in Python allows you to access the characters of a string from the end of the string.
# For example, the last character of the string "Hello" can be accessed using the index -1, the second last character can be accessed using the index -2, and so on.
print(B_string[-1]) # This will print the last character from the string "Hello World!", which is '!'.
print(B_string[-6:-2]) # This will print the characters from index -6 to index -2 of the string "Hello World!", which is 'Worl'.


###-- Modifying strings --###
Alpha = " This is a new string "
print(Alpha.upper()) # This is used to get the string in uppercase in the output.
print(Alpha.lower()) #  This is used to get the string in lowercase in the output.
print(Alpha.strip()) # This is used to strip off extra spaces in the start and end of the string 
print(Alpha.replace("T","G")) # This is used to replace a character from the string with other character,
                              #it does not completely change the string itself but just make aother cpy of it with the required changes.
print(Alpha.split("new")) # This is split method used to split into substring


###-- String Concatination --###
First = "This is the First string"
Second = "This is the Second String"
print( First + Second) # This will concatenate the First and Second String

print(First + " " + Second ) # This will add a space between the strings while also performing concatenation.