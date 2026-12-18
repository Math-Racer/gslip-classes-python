widths = [70, 12, 14]
row = "|"
for width in widths:
    row += " " * width + "|"
edges = []
for column, character in enumerate(row, 1):
    if character == "|":
        edges.append(column)
assert edges == [1, 72, 85, 100]
print("Board: 70; Jumps: 12; Game info: 14.")
print("Inner dividers: columns", edges[1], "and", edges[2])
