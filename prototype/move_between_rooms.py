"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


# TODO: Set the player's starting room for the simplified prototype.
current_room = "Great Hall"

# TODO: Create the gameplay loop required by the milestone.
# Within the loop, complete the required behavior in small steps:
#   1. Display the current room.
#   2. Prompt for a movement command or "exit".
#   3. Branch for a valid move, exit, or invalid input.
#   4. Update the room only after a valid movement command.
#   5. Continue until the required exit condition is reached.
while current_room != "exit":
    print(f"\nYou are currently in the {current_room}.")
    command = input("Enter a command (e.g., 'go south' or 'exit'): ").strip().lower()

    if command == "exit":
        current_room = "exit"
    elif command.startswith("go "):
        direction = command[3:].strip()
        if direction in rooms[current_room]:
           current_room = rooms[current_room][direction]
            print(f"You moved {direction} to the {current_room}.")
        else:
            print("You can't go that way.")
    else:
        print("Invalid command. Please enter a direction command or 'exit'.")

print("\nThanks for playing the game. Hope you enjoyed it!")

# TODO: Run and debug all milestone cases in prototype/README.md.
