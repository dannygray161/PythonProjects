rooms = {
    'Great Hall': {'South': 'Bedroom'},
    'Bedroom': {'North': 'Great Hall', 'East': 'Cellar'},
    'Cellar': {'West': 'Bedroom'}
}

# The variable to keep track of the player's current room.
current_room = 'Great Hall'

# Game intro and rules.
print("Text Adventure Game")
print("Move commands: go North, go South, go East, go West")
print("To exit the game, type 'exit'")
print("-" * 25)

# The game loop that goes on as long as the player isn't in the 'exit' room.
while current_room != 'exit':
    # Show the player where they are.
    print(f"You are in the {current_room}.")

    # Get the player's command.
    command = input("Enter your move: ").strip().lower()

    # Split the command to check for a move.
    command_parts = command.split()

    # Check for the exit command.
    if command == 'exit':
        current_room = 'exit'
        print("Thanks for playing!")

    # Check if the command is a two-word move.
    elif len(command_parts) == 2 and command_parts[0] == 'go':
        direction = command_parts[1].capitalize()

        # See if the direction is a valid move from the current room.
        if direction in rooms[current_room]:
            # Move the player to the new room.
            current_room = rooms[current_room][direction]

            # An additional check for a custom message when you return to the 'Great Hall'.
            if current_room == 'Great Hall':
                print("You return to the Great Hall.")

        else:
            # Let the player know they can't go that way.
            print("You can't go that way.")
    else:
        # Give an error message for an invalid or unrecognized command.
        print("Invalid command. Please enter a valid move or 'exit'.")

    print("-" * 25)