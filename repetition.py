excelent = 0
bad = 0

for i in range(50):
    name = input("Name: ")
    age = int(input("Age: "))
    opinion = int(input("Opinion (1-EXCELENT, 2-OK, 3-BAD): "))

    if opinion == 1:
        excelent += 1
    elif opinion == 3:
        bad += 1

print("Quantity of EXCELENT:", excelent)
print("Quantity of BAD:", bad)
print("Thank you for your feedback.")