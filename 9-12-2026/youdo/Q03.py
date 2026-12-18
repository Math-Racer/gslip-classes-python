n = int(input("Number of entries: "))
positive = negative = positive_sum = negative_sum = 0
for i in range(n):
    value = int(input("Entry: "))
    if value > 0:
        positive += 1
        positive_sum += value
    elif value < 0:
        negative += 1
        negative_sum += value
print("Positive count:", positive)
print("Negative count:", negative)
print("Positive sum:", positive_sum)
print("Negative sum:", negative_sum)
print("Total entries:", n)
