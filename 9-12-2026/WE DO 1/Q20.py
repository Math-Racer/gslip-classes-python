pos_1 = 0
pos_2 = 0

turn = 1
while pos_1 !=20 and pos_2 != 20:
    if turn==1:
        dice_1 = int(input("Enter dice for player 1: "))
        if dice_1 >=1 and dice_1 <=6:
            if pos_1==0:
                if dice_1==1:
                    pos_1=1
                    print(f"Positions: Player 1 is at {pos_1} and Player 2 is at {pos_2}")
                else:
                    print(f"Positions: Player 1 is at {pos_1} and Player 2 is at {pos_2}")

            else:
                if pos_1 + dice_1 <=20:
                    pos_1 = pos_1+dice_1
                    print(f"Positions: Player 1 is at {pos_1} and Player 2 is at {pos_2}")
                else:
                    print(f"Positions: Player 1 is at {pos_1} and Player 2 is at {pos_2}")
            turn = 2
        else:
            print("invalid dice")

    elif turn ==2:
        dice_2 = int(input("Enter dice for player 2: "))
        if dice_2 >=1 and dice_2 <=6:
            if pos_2==0:
                if dice_2==1:
                    pos_2=1
                    print(f"Positions: Player 1 is at {pos_1} and Player 2 is at {pos_2}")
                else:
                    print(f"Positions: Player 1 is at {pos_1} and Player 2 is at {pos_2}")
            else:
                if pos_2 + dice_2 <=20:
                    pos_2 = pos_2+dice_2
                    print(f"Positions: Player 1 is at {pos_1} and Player 2 is at {pos_2}")
                else:
                    print(f"Positions: Player 1 is at {pos_1} and Player 2 is at {pos_2}")
            turn = 1
        else:
            print("invalid dice")

if turn==1:
    print("Winner is Player 2")
else:
    print("Winner is Player 1")
