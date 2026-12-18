border = "+" + "-" * 98 + "+"
row = "|" + " " * 98 + "|"
frame = [border] + [row] * 28 + [border]

assert len(frame) == 30
for i, line in enumerate(frame):
    edge = "+" if i in (0, 29) else "|"
    assert len(line) == 100 and line[0] == line[-1] == edge
print("30 rows; each framed line is 100 columns.")
