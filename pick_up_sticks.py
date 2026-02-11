"""
pick_up_sticks
Evan Blanton
February 11th, 2026
Two players take turns inputting how many sticks they want to take from a pile until none remain.
"""

remaining_sticks = 13
turn_number = 0
current_player = 1
min_sticks = 1
max_sticks = 4

print("Welcome to Pick Up Sticks. To start, there are 13 sticks. Players will take turns taking one to four sticks from the pile until there are none left. The player that picks up the last stick win!")

while remaining_sticks > 0:
    turn_number += 1
    if (turn_number % 2 == 0):
        current_player = 2
    else:
        current_player = 1
    
    print("\nThere are", remaining_sticks, "stick(s) left.")
    print("Player", str(current_player) + "'s turn")
    sticks_taken = int(input("How many sticks will you pick up? "))
    while (sticks_taken > max_sticks or sticks_taken < min_sticks):
        sticks_taken = int(input("Invalid amount. How many sticks will you pick up? "))
    remaining_sticks -= sticks_taken

print("\nThere are no sticks left, Player", current_player, "wins!")