minutes = int(input("Enter minutes: "))

hours = minutes // 60
remaining_minutes = minutes % 60

print(f"{hours}H {remaining_minutes}M")
