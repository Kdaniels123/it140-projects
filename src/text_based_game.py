"""Project Two starter for the student's text-based adventure game."""

# Author: Kobe Daniels


def show_instructions():
    """Display the game objective and available commands."""
    print("\n=== CYBER HEIST: TEXT ADVENTURE ===")
    print("Collect all 6 security items before entering the Server Core with the Rogue AI!")
    print("Move commands: go north, go south, go east, go west")
    print("Inventory command: get <item name>")
    print("-" * 45)
    


def show_status(current_room, inventory, rooms):
    """Display the player's current game status."""
    print(f"\nYou are in the {current_room}")
    print(f"Inventory: {inventory}")
    
    # TODO: Show the current-room item when one is available.
    room_item = rooms[current_room].get("item")
    if room_item and room_item != "Rogue AI":
        print(f"You see a {room_item}")

    print("-" * 45)
    


def main():
    """Run the main gameplay loop."""
    rooms = {
        "Lobby": {
            "north": "Security Desk",
            "east": "Breakroom",
            "south": "Hallway",
            "west": "Storage Closet",
        },
        "Security Desk": {
            "south": "Lobby",
            "east": "IT Lab",
            "item": "Keycard",
        },
        "IT Lab": {
            "west": "Security Desk",
            "north": "Server Core",
            "item": "Decryption Drive",
        },
        "Breakroom": {
            "west": "Lobby",
            "item": "Energy Drink",
        },
        "Hallway": {
            "north": "Lobby",
            "east": "Archives",
            "item": "Badge",
        },
        "Archives": {
            "west": "Hallway",
            "item": "Signal Jammer",
        },
        "Storage Closet": {
            "east": "Lobby",
            "item": "Signal Jammer",
        },
        "Server Core": {
            "south": "IT Lab",
            "item": "Rogue AI",
        },
    }
    
    current_room = "Lobby"
    inventory = []
    total_items_needed = 6
    
    show_instructions()

    while True:
        show_status(current_room, inventory, rooms)

        command = input("Enter your move: ").strip()
        command_lower = command.lower()
        
        #   - Handle valid movement commands.
        if command_lower.startswith("go "):
            direction = command_lower.split(" ", 1)[1].strip()
            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
                print(f"You move {direction} to the {current_room}.")
            else:
                print("You can't go that way!")
            
    #   - Handle valid get-item commands.
    elif command_lower.startswith("get "):
        item_name = command[4:].strip()
        room_item = rooms[current_room].get("item")

        if (
            room_item
            and room_item != "Rogue AI"
            and item_name.lower() == room_item.lower()
        ):
            inventory.append(room_item)
            del rooms[current_room]["item"]
            print(f"{room_item} retrieved!")
        else:
            print(f"Can't get {item_name}!")
    #   - Validate invalid commands.
    else:
        print("Invalid command! Use 'go <direction>' or 'get <item name>'.")
    if rooms[current_room].get("item") == "Rogue AI":
        if len(inventory) >= total_items_needed:
            print("\nCongratulations! You collected all items and defeated the Rogue AI!")
            print("Thanks for playing the game. Hope you enjoyed it.")
        else:
            print("\nNOM NOM...GAME OVER!")
            print("Thanks for playing the game. Hope you enjoyed it.")
    


if __name__ == "__main__":
    main()
