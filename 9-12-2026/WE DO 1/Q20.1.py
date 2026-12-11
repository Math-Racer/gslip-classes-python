pos_1,pos_2 = 0,0
turn = 1
while pos_1 !=20 and pos_2 != 20:
    dice = int(input(f"Enter dice for player {turn}: "))
    if turn==1:
        if dice >=1 and dice <=6:
            if pos_1==0:
                if dice==1:
                    pos_1=1
            else:
                if pos_1 + dice <=20:
                    pos_1 = pos_1+dice
            print(f"Positions: Player 1 is at {pos_1} and Player 2 is at {pos_2}")
            turn = 2
        else:
            print("invalid dice")
    else:
        if dice >=1 and dice <=6:
            if pos_2==0:
                if dice==1:
                    pos_2=1
            else:
                if pos_2 + dice <=20:
                    pos_2 = pos_2+dice
            print(f"Positions: Player 1 is at {pos_1} and Player 2 is at {pos_2}")
            turn = 1
        else:
            print("invalid dice")
print(f"Winner is Player {3-turn}")