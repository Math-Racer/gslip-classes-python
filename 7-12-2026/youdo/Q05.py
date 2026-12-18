rows = []
for start in range(1, 101, 10):
    row = list(range(start, start + 10))
    if len(rows) % 2:
        row.reverse()
    rows.append(row)

numbers = [n for row in rows for n in row]
assert sorted(numbers) == list(range(1, 101))
for i, row in enumerate(rows):
    step = 1 if i % 2 == 0 else -1
    assert all(row[j + 1] - row[j] == step for j in range(9))
for label, row in zip(["Bottom", "Next", "Top"], [rows[0], rows[1], rows[-1]]):
    print(f"{label} row: {row[0]} → {row[-1]}")
jumps = {3: 22, 8: 30, 17: 7, 28: 84, 52: 29, 58: 77, 80: 41, 99: 54}
assert 3 in rows[0] and jumps[3] == 22
assert 99 in rows[-1] and jumps[99] == 54
print("3↑22 is on the bottom row; 99↓54 is on the top row.")
