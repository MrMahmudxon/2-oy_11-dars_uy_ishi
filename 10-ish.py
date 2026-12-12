numbers = (14, 7, 22, 9, 31, 16, 5, 40, 11)

juft = 0
toq = 0
juft_yigindi = 0
toq_yigindi = 0

for son in numbers:
    if son % 2 == 0:
        juft += 1
        juft_yigindi += son
    else:
        toq += 1
        toq_yigindi += son

print("Juft sonlar:", juft)
print("Toq sonlar:", toq)
print("Juft yig'indi:", juft_yigindi)
print("Toq yig'indi:", toq_yigindi)