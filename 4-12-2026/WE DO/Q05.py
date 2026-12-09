sideA = int(input("Side 1: "))
sideB = int(input("Side 2: "))
sideC = int(input("Side 3: "))

if sideA + sideB > sideC and sideA + sideC >sideB and sideB + sideC > sideA:
    print("Valid triangle")
else:
    print("Not a valid triangle")