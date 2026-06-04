num = int(input("Enter a number: "))
temp_num = abs(num)
digit_sum = 0

while temp_num > 0:
    digit = temp_num % 10
    digit_sum += digit
    temp_num //= 10
print(f"The sum of digits in {num} is: {digit_sum}")