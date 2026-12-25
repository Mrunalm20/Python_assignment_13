No = int(input("Enter number: "))

Total = 0

for i in range(1, No):
    if No % i == 0:
        Total = Total + i

if Total == No:
    print("Perfect Number")
else:
    print("Not a Perfect Number")