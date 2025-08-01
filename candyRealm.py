#Stephanie Heimbrecht, 7-20-25
#Assignment 6 - this is a version of Candy Land but called 'Candy Realm'

import random

# Global constants for game
COLORS = ['Y', 'B', 'G', 'R']
BOARD_SIZE = 20
board_list = []
player_positions_list = [0] * 4
player_types = [""] * 4

def boardsetup():
    for _ in range(BOARD_SIZE):
        board_list.append(random.choice(COLORS))
    print("\n" + "---" * 20)
    print("Welcome to the Candy Realm!")
    print("---" * 20)
    print_board()

def print_board():
    positions_to_players = {i: [] for i in range(BOARD_SIZE)}
    for player_number in range(1, 5):
        player_index = player_number - 1
        pos = player_positions_list[player_index]
        if player_types[player_index] != '':
            positions_to_players[pos].append(str(player_number))      
    # Find the maximum height of any player stack to know how many lines to print
    max_stack_height = 0
    if positions_to_players:
        max_stack_height = max(len(players) for players in positions_to_players.values())
        
    for i in range(max_stack_height - 1, -1, -1):# Print a separate line for each level of the player stack
        line = []
        for pos in range(BOARD_SIZE):
            players_on_tile = positions_to_players[pos]
            if i < len(players_on_tile):
                line.append(f"{players_on_tile[i]:^3}")
            else:
                line.append("   ")
        print("      " + " ".join(line))
            
    # Print the board tiles themselves, aligned with the player markers
    aligned_board_tiles = [f"{tile:^3}" for tile in board_list]
    print("START " + " ".join(aligned_board_tiles) + " GOAL!")
    print("---" * 20)

def move_player(player_number, spaces_to_move):
    player_index = player_number - 1
    current_position = player_positions_list[player_index]
    new_position = current_position + spaces_to_move

    if new_position >= BOARD_SIZE - 1:
        player_positions_list[player_index] = BOARD_SIZE - 1
        print(f"\nPlayer {player_number} has reached the GOAL! Player {player_number} wins!")
        return False
    
    player_positions_list[player_index] = new_position
    print(f"Player {player_number} moved {spaces_to_move} spaces to position {new_position + 1}.")
    return True

def shuffle_deck():
    print("The deck has been shuffled!")
    return random.choice(COLORS)

def turn(player_number, drawn_card):
    player_index = player_number - 1
    current_position = player_positions_list[player_index]
    
    for next_tile_index in range(current_position + 1, BOARD_SIZE):
        if board_list[next_tile_index] == drawn_card:
            spaces_to_move = next_tile_index - current_position
            return spaces_to_move
    
    # If the card color doesn't exist ahead, move to the end
    return BOARD_SIZE - 1 - current_position

def main():
    print("Candy Realm!")
    print("\nBy: Stephanie Heimbrecht\n [COM S 1270 1]\n")
    while True:
        main_menu = input("MAIN MENU: [p]lay, [i]nstructions, or [q]uit? ").lower()
        if main_menu == 'p':
            while True:
                try:
                    humans = int(input("How many human players [1-4]? "))
                    if 1 <= humans <= 4:
                        break
                    else:
                        print("Number of players must be between 1 and 4. Please try again.")
                except ValueError:
                    print("Invalid input! Try again.")
            for i in range(4):
                if i < humans:
                    player_types[i] = 'human'
                else:
                    player_types[i] = 'computer'
            boardsetup()
            game_active = True
            while game_active:
                for player_number in range(1, 5):
                    player_index = player_number - 1
                    if player_types[player_index] == '':
                        continue
                    
                    print(f"\n--- Player {player_number}'s Turn ({player_types[player_index]}) ---")

                    # Simulate drawing a card
                    drawn_card = random.choice(COLORS)
                    
                    if player_types[player_index] == "computer":
                        # Computer plays automatically
                        choice = random.choice(['d', 's'])
                        print(f"Drawn card is '{drawn_card}'. Computer chooses to [{choice}].")
                    else: # Human player
                        while True:
                            choice = input(f"Drawn card is '{drawn_card}'. Would you like to [d]raw a card or [s]huffle the deck? ").lower()
                            if choice in ['d', 's']:
                                break
                            else:
                                print("Invalid choice. Please enter 'd' or 's'.")
                    
                    if choice == 's':
                        drawn_card = shuffle_deck()
                        print(f"New card is '{drawn_card}'.")
                        
                    spaces = turn(player_number, drawn_card)
                    game_active = move_player(player_number, spaces)
                    
                    # If game is no longer active, break out of the player loop
                    if not game_active:
                        break
                
                # Check if the game is still active after the full round
                if game_active:
                    print("\n--- End of Round ---")
                    print_board()
                    input("Press Enter to continue to the next round...")
            
        elif main_menu == 'i':
            print("\n" + "---" * 20)
            print("INSTRUCTIONS:")
            print("Candy Realm is a simple game where players move their pawns along a path.")
            print("On your turn, you can either [d]raw a card or [s]huffle the deck to get a new card.")
            print("Drawing a card moves you to the next space of that color on the board.")
            print("The first player to reach the 'GOAL!' space wins the game.")
            print("---" * 20)
            
        elif main_menu == 'q':
            print("Thanks for playing!")
            break
        else:
            print("Invalid input; please enter 'p', 'i', or 'q'.")

if __name__ == "__main__":
    main()