# Logical Operators in Python

print("AND Operator:")
num = 10
print(num > 5 and num > 15)
print(num > 5 and num < 15)
print(num < 5 and num > 15)
print(num < 5 and num < 15)

print("\nOR Operator:")
num = 30
print(num > 25 or num > 10)
print(num > 25 or num < 10)
print(num < 25 or num > 10)
print(num < 25 or num < 10)

print("\nNOT Operator:")
num = 5
print(not (num > 10))
print(not (num < 10))

print("\nCombining Operators:")
num = 15
print(num > 10 and num > 20)
print(num < 10 or num > 30)
print(not (num > 20) and num < 30)
print((num > 10 or num < 20) and num > 30)
