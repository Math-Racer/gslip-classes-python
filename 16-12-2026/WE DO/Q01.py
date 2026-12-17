listA = [12, 42, 31, 14, 5]
listA_copy = listA.copy()
greatest = listA_copy[0]
for i in listA_copy:
    if i > greatest:
        greatest = i
listA_copy.remove(greatest)

greatest = listA_copy[0]
for i in listA_copy:
    if i > greatest:
        greatest = i
print(greatest)
