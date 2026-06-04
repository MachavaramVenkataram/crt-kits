numbers = [1, 2, 35, 6, 8, 6, 5, 8, 99, 0, 66]

even = [n for n in numbers if n % 2 == 0]
odd = [n for n in numbers if n % 2 != 0]

print("Original list:", numbers)
print("Even numbers:", even)
print("Odd numbers:", odd)
print("Even count:", len(even))
print("Odd count:", len(odd))
