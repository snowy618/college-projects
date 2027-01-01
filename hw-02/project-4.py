number = int(input("Enter an integer: "))

last_digit = number % 10
without_last = number // 10

print("Last digit:", last_digit)
print("Number without last digit:", without_last)
