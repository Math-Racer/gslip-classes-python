listA = [234, 42,34,23, 87, 98,20,343]
listOdd = []
listEven = []
for i in listA:
    if i % 2 == 0:
        listEven.append(i)
    else:
        listOdd.append(i)
print("List of even", listEven)
print("List of odd", listOdd)