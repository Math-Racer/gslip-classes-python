player = computer = 99
jumps = {3: 22, 8: 30, 17: 7, 28: 84, 52: 29, 58: 77, 80: 41, 99: 54}
info = [f"Maya: {player}", f"Computer: {computer}", "↑ Ladder", "↓ Snake"]
border = "+" + "-" * 70 + "+" + "-" * 12 + "+" + "-" * 14 + "+"
print(border)
print(f"|{'Board':70}|{'Jumps':12}|{'Game info':14}|")
print(border)
for r in range(9, -1, -1):
    start = r * 10 + 1
    row = list(range(start, start + 10))
    if r % 2:
        row.reverse()
    board = ""
    labels = []
    for n in row:
        marks = "P" if n == player else ""
        if n == computer:
            marks += "C"
        if n in jumps:
            arrow = "↑" if jumps[n] > n else "↓"
            marks += arrow
            labels.append(f"{n}{arrow}{jumps[n]}")
        board += f"{n:4}{marks:3}"
    message = info[9-r] if 9-r < len(info) else ""
    print(f"|{board}|{' '.join(labels):12}|{message:14}|")
for i in range(16):
    print(f"|{'':70}|{'':12}|{'':14}|")
print(border)
