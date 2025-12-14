# Daniel Gray
# Text-based adventure game.
# The game's objective is to collect all items before entering the villain's room.

def show_instructions():
    """
    Displays the game's introduction, objective, and commands.
    """
    print("Welcome to the Castle Adventure Game!")
    print("Collect all the items to win. Avoid the Dragon's lair until you're ready!")
    print("Commands: 'go [direction]', 'get [item]', 'exit'")
    print("-" * 40)


def show_status(current_room, inventory, rooms):
    """
    Shows the player's current location, inventory, and the item in the room.
    """
    print(f"You are in the {current_room}.")
    print(f"Inventory: {inventory}")

    # Check for an item in the room and display it.
    item_in_room = rooms.get(current_room, {}).get('item')
    if item_in_room and item_in_room != 'none':
        print(f"You see a {item_in_room}.")
    print("-" * 40)


def main():
    """
    The main game loop and logic.
    """
    # A dictionary for the game map and items. The villain is identified by the 'Dragon' item.
    rooms = {
        'Great Hall': {'South': 'Bedroom', 'East': 'Dining Room', 'item': 'none'},
        'Bedroom': {'North': 'Great Hall', 'East': 'Cellar', 'South': 'Kitchen', 'item': 'Armor'},
        'Cellar': {'West': 'Bedroom', 'item': 'Helmet'},
        'Dining Room': {'West': 'Great Hall', 'item': 'Dragon'},
        'Kitchen': {'North': 'Bedroom', 'East': 'Pantry', 'item': 'Sword'},
        'Pantry': {'West': 'Kitchen', 'item': 'Shield'}
    }

    # Define all collectible items.
    items_to_collect = ['Armor', 'Helmet', 'Sword', 'Shield']

    # Initialize player's starting location and empty inventory.
    current_room = 'Great Hall'
    inventory = []

    show_instructions()

    while True:
        show_status(current_room, inventory, rooms)

        # Check for win/loss conditions.
        if len(inventory) == len(items_to_collect):
            print("Congratulations! You have collected all items and defeated the Dragon!")
            break

        if rooms[current_room].get('item') == 'Dragon':
            print("NOM NOM...GAME OVER!")
            break

        command = input("Enter your move: ").strip().lower()
        command_parts = command.split()

        # Handle different commands.
        if command == 'exit':
            print("Thanks for playing!")
            break

        # Handle "go" commands.
        elif len(command_parts) == 2 and command_parts[0] == 'go':
            direction = command_parts[1].capitalize()
            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
            else:
                print("You can't go that way.")

        # Handle "get" commands.
        elif len(command_parts) == 2 and command_parts[0] == 'get':
            item_name = command_parts[1].capitalize()
            if rooms[current_room].get('item') == item_name:
                inventory.append(item_name)
                print(f"You've collected the {item_name}!")
                del rooms[current_room]['item']  # Remove the item from the room.
            else:
                print(f"Can't get {item_name}.")

        # Handle invalid commands.
        else:
            print("Invalid command. Try again.")


if __name__ == "__main__":
    main()