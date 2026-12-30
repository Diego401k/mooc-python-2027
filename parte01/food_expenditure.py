veces_s = int(input("How many times a week do you eat at the student cafeteria? "))
presio_t = float(input("The price of a typical student lunch? "))
gasto_s = float(input("How much money do you spend on groceries in a week? "))

total = veces_s * presio_t + gasto_s
daily = total / 7
weekly = total

print("Average food expenditure:")
print(f"Daily: {daily} euros")
print(f"Weekly: {weekly} euros")
