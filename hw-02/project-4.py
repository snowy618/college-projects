number = int(input("Enter an integer: "))

last_digit = number % 10
without_last = number // 10

print(f"Last digit: {last_digit}")
print(f"Number without last digit: {without_last}")
