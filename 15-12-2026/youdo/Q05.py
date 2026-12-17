print("Snakes and Ladders")
print("Human player vs Computer")
name = input("Enter player name: ")
print("Player:",name)
p = int(input("Enter player die [1-6]: "))
print("Player roll:",p)
c = int(input("Enter computer die [1-6]: "))
print("Computer roll:",c)
print("Setup and rolls")
print("Player:",name)
print("Player roll:",p)
print("Computer roll:",c)
print("Matchup:",name,"vs Computer")
print("Starting positions")
print(name + ": 0")
print("Computer: 0")
print("Goal square: 100")
print(f"Next turn: {name} (die {p})")
print(f"Following turn: Computer (die {c})")
print("Cell: [22]")
print("Cell: [ 22]")
print("Cell: [ 22P]")
print("Cell: [ 22C]")
print("Player: [ 22P]")
print("Computer: [ 22C]")
print("Shared square: [ 22PC]")
print("Off-board: [ 22]")
cases = [(1, 0, 0), (100, 0, 0), (22, 22, 4), (100, 100, 0), (4, 22, 4), (99, 0, 99), (4, 4, 4), (100, 100, 100), (1, 0, 8), (2, 8, 0)]
for i in range(len(cases)):
    num, player, computer = cases[i]
    print(f"Case {i+1} input or setup: {num}, P{player}, C{computer}")
    cell = str(num)
    if num == player:
        cell += "P"
    if num == computer:
        cell += "C"
    print("Expected: [" + cell.rjust(5) + "]")
line = "+" + "-"*50 + "+" + "-"*12 + "+" + "-"*14 + "+"
print(line)
print(f"|{'Board':50}|{'Jumps':12}|{'Game info':14}|")
print(line)
for row in range(9,-1,-1):
    cells = ""
    for col in range(10):
        if row % 2 == 0:
            num = row*10 + col + 1
        else:
            num = row*10 + 10 - col
        cell = str(num)
        if num == p:
            cell += "P"
        cells += cell.rjust(5)
    info = ""
    if row == 9:
        info = name + ": " + str(p)
    elif row == 8:
        info = "Computer: 0"
    print(f"|{cells}|{'':12}|{info:14}|")
print(line)

