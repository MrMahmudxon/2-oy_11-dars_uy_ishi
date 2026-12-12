numbers = ()
yigindi = 0

for i in range(6):
    son = int(input("Son kiriting: "))
    numbers += (son,)

for son in numbers:
    if son % 2 == 0:
        yigindi += son

print("Tuple:", numbers)
print("Juft sonlar yig'indisi:", yigindi)