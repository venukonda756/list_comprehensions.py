# 1. Create a set of even numbers from 1 to 10
even = {i for i in range(1,11) if i % 2 == 0}
print(even)

# 2. Create a set of unique letters from "mississippi"
letters = {i for i in "mississippi"}
print(letters)

# 3. Convert all words to lowercase and remove duplicates
words = ["Python", "python", "JAVA", "java", "C++"]
result = {i.lower() for i in words}
print(result)

# 4. Create a dictionary where numbers 1 to 5 are keys and their squares are values
square = {i:i**2 for i in range(1,6)}
print(square)

# 5. Create a dictionary where key = word and value = length of word
words = ["apple", "dog", "car"]
length = {i:len(i) for i in words}
print(length)

# 6. Create a dictionary where numbers 1 to 5 are keys and values are "even" or "odd"
numbers = {i:"Even" if i % 2 == 0 else "Odd" for i in range(1,6)}
print(numbers)

# 7. Create a generator for numbers doubled from 1 to 5 and convert it into a tupl
gen = (i*2 for i in range(1,6))
result = tuple(gen)
print(result)

# 8. Find the sum of squares from 1 to 5 using a generator expression
total = sum(i**2 for i in range(1,6))
print(total)