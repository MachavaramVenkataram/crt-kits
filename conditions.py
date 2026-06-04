age = int(input("Enter your age: "))
if age >= 18:
    print("You are eligible to vote")
else:
    print("You are not eligible to vote")
#ternary operator
result = "Eligible to vote" if age >= 18 else "Not eligible to vote"
print(result)