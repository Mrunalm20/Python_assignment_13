No = int(input("Enter number: "))

Binary = 0
Place = 1

while No > 0:
    Rem = No % 2
    Binary = Binary + (Rem * Place)
    No = No // 2
    Place = Place * 10

print(Binary)