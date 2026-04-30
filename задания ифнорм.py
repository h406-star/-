pm25 = [
42, 18, 67, 31, 55, 12, 78, 49, 23, 88,
34, 61, 15, 72, 28, 51, 19, 83, 37, 64,
11, 45, 92, 26, 58, 33, 71, 16, 47, 39
]

s = 0
for x in pm25:
    s = s + x

average = s / len(pm25)

sum_above = 0
for x in pm25:
    if x > average:
        sum_above = sum_above + x

print("Середнє значення за місяць:", average)
print("Сума значень, що перевищують середнє:", sum_above)