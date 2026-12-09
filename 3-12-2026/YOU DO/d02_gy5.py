game_title = "Snakes and Ladders"
print(game_title)
print("Two players race to square 100")
first_player_name = input("Enter the First Player: ")
second_player_name  = input("Enter the Second Player: ")
print(f"First player: {first_player_name}")
print(f"Second Player: {second_player_name}")
player_position = 0
computer_position = 0
player_die_value = int(input("Enter player die [1-6]: "))
print(f"Player roll: {player_die_value}")
computer_die_value = int(input("Enter computer die [1-6]: "))
print(f"Computer roll: {computer_die_value}")

print("\nSetup and rolls")
print(f"First player: {first_player_name}")
print(f"Second Player: {second_player_name}")
print(f"Player roll: {player_die_value}")
print(f"Computer roll: {computer_die_value}")

matchup_line = f"Matchup: {first_player_name} vs {second_player_name}"
print(matchup_line)

print("\nStarting positions")
print(f"{first_player_name}: {player_position}")
print(f"{second_player_name}: {computer_position}")

GOAL_SQUARE = 100
print(f"Goal square: {GOAL_SQUARE}")

active_side = first_player_name
print(f"Next turn: {active_side} (die {player_die_value})")
print(f"Following turn: {second_player_name} (die {computer_die_value})")