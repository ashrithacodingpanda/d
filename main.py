num = int(input("Enter a number: "))

digits = str(num)
total = 0

for i in range(len(digits)):
    total += int(digits[i]) ** (i + 1)

if total == num:
    print("Disarium Number")
else:
    print("Not a Disarium Number")