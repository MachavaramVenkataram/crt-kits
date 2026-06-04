limit = int(input("Enter an upper limit for even numbers: "))

if limit > 0:
    print(f"Even numbers up to {limit}:")
    for i in range(2, limit + 1, 2):
        print(i)
elif limit == 0:
    print("There are no even numbers up to 0 (excluding 0 itself).")
else:
    print("Please enter a non-negative integer for the limit.")