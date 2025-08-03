"""
1. Numeric Types:

int (Integers): Whole numbers (positive, negative, or zero) of arbitrary precision (no practical limit to their size).


Examples: 10, -500, 0, 12345678901234567890

float (Floating-point numbers): Numbers with a decimal point.

Examples: 3.14, -0.5, 2.0, 1.23e-5

complex (Complex numbers): Numbers with a real and imaginary part (e.g., a + bj).


Examples: 3 + 4j, 1j, -2.5 + 0.5j

2. Sequence Types: (Ordered collections of items)

str (Strings): Sequences of Unicode characters, used for text. Immutable (cannot be changed after creation).

Examples: "Hello, World!", 'Python'

list (Lists): Ordered, mutable (changeable) collections of items. Can hold items of different data types.


Examples: [1, 2, 3], ['apple', 'banana', 'cherry'], [1, 'hello', True]

tuple (Tuples): Ordered, immutable collections of items. Often used for fixed collections of related data.


Examples: (1, 2, 3), ('red', 'green', 'blue')

range: An immutable sequence of numbers, often used for looping a specific number of times.

Example: range(5) (represents numbers 0, 1, 2, 3, 4)

3. Mapping Type:

dict (Dictionaries): Unordered collections of key-value pairs. Keys must be unique and immutable, values can be of any type.

Examples: {'name': 'Alice', 'age': 30}, {'city': 'New York', 'zip': '10001'}

4. Set Types: (Unordered collections of unique items)

set (Sets): Unordered, mutable collections of unique items. Useful for mathematical set operations.

Examples: {1, 2, 3}, {'a', 'b', 'c'}

frozenset (Frozen Sets): Immutable version of set.

5. Boolean Type:

bool (Booleans): Represents truth values: True or False.

Examples: True, False (Note: True and False are actually subclasses of int, where True is 1 and False is 0, but it's best to think of them as distinct boolean values).

6. Binary Types: (For handling binary data)

bytes: Immutable sequences of bytes.

bytearray: Mutable sequences of bytes.

memoryview: Allows direct access to the internal data of an object without copying it.

7. None Type:

NoneType: Represents the absence of a value or a null value. Only one value of this type: None.

Example: None

Beyond these built-in types, you can also have:

Custom Classes/Objects: When you define your own classes, instances of those classes become custom data types.

Module Types: Represents imported modules.

Function Types: Represents functions.

File Objects: When you open files.

"""

# An integer (whole number)
age = 30
print(age, type(age))

# A floating-point number (number with decimals)
price = 19.99
print(price)

# A string (text)
name = "Alice"
print(name)

# A boolean (True or False)
is_student = True
print(is_student)

# Reassigning a variable (variables can change their type!)
value = 10
print(value)
value = "Hello"
print(value)

none_value= None
print(none_value)