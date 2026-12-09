game_title = "Snakes and Ladders"
print(game_title)
print("Two players race to square 100")
first_player_name = input("Enter the First Player: ")
second_player_name  = input("Enter the Second Player: ")
print(f"First player: {first_player_name}")
print(f"Second Player: {second_player_name}")
player_position = 0
computer_position = 0

print("\n")
print(f"First player: {first_player_name}")
print(f"Second Player: {second_player_name}")

matchup_line = f"\nMatchup: {first_player_name} vs {second_player_name}"
print(matchup_line)

print("\nStarting positions")
print(f"{first_player_name}: {player_position}")
print(f"{second_player_name}: {computer_position}")

GOAL_SQUARE = 100
print(f"Goal square: {GOAL_SQUARE}")

active_side = first_player_name
print(f"Next turn: {active_side}\n") # print(f"Next turn: {active_side} (die {player_die_value})")
# print(f"Following turn: {second_player_name} (die {computer_die_value})")

player_die_value = int(input(f"Enter {first_player_name}'s die [1-6]: "))
if player_die_value==1:
    player_position = 1
print(f"{first_player_name} enters: 0 → {player_position}")
print(f"Positions: {first_player_name} {player_position}, {second_player_name} {computer_position}")

computer_die_value = int(input(f"\nEnter {second_player_name}'s die [1-6]: "))
if computer_die_value==1:
    computer_position = 1
print(f"{second_player_name} enters: 0 → {computer_position}")
print(f"Positions: {first_player_name} {player_position}, {second_player_name} {computer_position}")

print("\n")
player_die_value = int(input(f"Enter {first_player_name}'s die [1-6]: "))
print(f"{first_player_name} moves: {player_position} → {player_position+player_die_value}")
player_position = player_position + player_die_value
print(f"Positions: {first_player_name} {player_position}, {second_player_name} {computer_position}")
computer_die_value = int(input(f"Enter {second_player_name}'s die [1-6]: "))
print(f"{second_player_name} moves: {computer_position} → {computer_position+computer_die_value}")
computer_position = computer_position + computer_die_value
print(f"Positions: {first_player_name} {player_position}, {second_player_name} {computer_position}")

print("\nFinish-rule check")
temp1 = player_position
temp2 = computer_position
player_die_value = int(input(f"Enter {first_player_name}'s die [1-6]: "))
player_position = 97
computer_position = 92
winner = 100
if (player_position+player_die_value>GOAL_SQUARE):
    print(f"{first_player_name} at {player_position}: overshoot")
elif (player_position+player_die_value==winner):
    print(f"{first_player_name} at {player_position}: wins at 100")
else:
    print(f"{first_player_name} moves: {player_position} → {player_position+player_die_value}")
    player_position = player_position + player_die_value
print(f"Positions: {first_player_name} {player_position}, {second_player_name} {computer_position}")
player_position = temp1
computer_position = temp2

print("\nMain game resumes")
player_die_value = int(input(f"Enter {first_player_name}'s die [1-6]: "))
print(f"{first_player_name} moves: {player_position} → {player_position+player_die_value}")
player_position = player_position + player_die_value
print(f"Positions: {first_player_name} {player_position}, {second_player_name} {computer_position}")

computer_die_value = int(input(f"\nEnter {second_player_name}'s die [1-6]: "))
print(f"{second_player_name} moves: {computer_position} → {computer_position+computer_die_value}")
computer_position = computer_position + computer_die_value
print(f"Positions: {first_player_name} {player_position}, {second_player_name} {computer_position}")

player_die_value = int(input(f"Enter {first_player_name}'s die [1-6]: "))
print(f"{first_player_name} moves: {player_position} → {player_position+player_die_value}")
player_position = player_position + player_die_value
print(f"Positions: {first_player_name} {player_position}, {second_player_name} {computer_position}")

computer_die_value = int(input(f"Enter {second_player_name}'s die [1-6]: "))
print(f"{second_player_name} moves: {computer_position} → {computer_position+computer_die_value}")
computer_position = computer_position + computer_die_value
print(f"Positions: {first_player_name} {player_position}, {second_player_name} {computer_position}")

print("\nFinish-rule check")
temp1 = player_position
temp2 = computer_position
computer_die_value = int(input(f"Enter {second_player_name}'s die [1-6]: "))
player_position = 94
computer_position = 98
winner = 100
if (computer_position+computer_die_value>GOAL_SQUARE):
    print(f"{second_player_name} at {computer_position}: overshoot")
elif (computer_position+computer_die_value==winner):
    print(f"{second_player_name} at {computer_position}: wins at 100")
else:
    print(f"{second_player_name} moves: {computer_position} → {computer_position+computer_die_value}")
    computer_position = computer_position + computer_die_value
print(f"Positions: {first_player_name} {player_position}, {second_player_name} {computer_position}")
player_position = temp1
computer_position = temp2