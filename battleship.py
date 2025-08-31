#############################################################
# FILE : ex4.py
# WRITER : Sophia_Rukhadze , sophiarukhadze , 345644744
# EXERCISE : intro2cs2 2024
# DESCRIPTION : Battleship game implementation with different functions
#############################################################

import helper

def init_board(rows, cols):
    #returning an empty board filled with water
    #the board consists of a list of rows, each row being a list of integers
    #cells - with the constant WATER from the helper.py
    return [[helper.WATER for _ in range(cols)] for _ in range(rows)]


def valid_ship(board, size, loc):
    # checking whether the ship can be placed in valid places
    # the ship is placed vertically downward starting from the given location
    row, col = loc
    num_rows = len(board)
    if num_rows == 0:
        return False
    num_cols = len(board[0])

    if row < 0 or col < 0 or row >= num_rows or col >= num_cols:
        return False

    if row + size > num_rows:
        return False

    for i in range(size):
        if board[row + i][col] != helper.WATER:
            return False

    return True


def cell_name_to_loc(name):
    # converting the cell names provided by the user to coordinate tuples
    # making it accept both lowercase and uppercase letters
    col_char = name[0].upper()
    row_str = name[1:]
    col_index = ord(col_char) - ord('A')
    row_index = int(row_str) - 1
    return (row_index, col_index)

#creating a board for the player to place ships on
def create_player_board(rows, cols, ship_sizes):
    board = init_board(rows, cols)

    for size in ship_sizes:
        placed = False
        #asking until a valid placement is made
        while not placed:
            helper.show_board(board)
            prompt = 'Enter location for the ship of size ' + str(size) + ': '
            user_input = helper.get_input(prompt)

            #treating it as an empty string if nothing is returned
            if user_input is None:
                user_input = ''

            #checking the format
            if not helper.is_cell_name(user_input):
                helper.show_msg('Invalid location')
                continue

            location = cell_name_to_loc(user_input)
            if valid_ship(board, size, location):
                row, col = location
                for i in range(size):
                    board[row + i][col] = helper.SHIP
                placed = True

            else:
                helper.show_msg('Invalid location')

    return board



def create_computer_board(rows, cols, ship_sizes):
    #placing ships randomly in valid positions on a board
    board = init_board(rows, cols)
    for size in ship_sizes:
        valid_location = set()
        for r in range(rows):
            for c in range(cols):
                if valid_ship(board, size, (r, c)):
                    valid_location.add((r, c))

        loc = helper.choose_ship_location(board, size, valid_location)
        start_row, start_col = loc
        for i in range(size):
            board[start_row + i][start_col] = helper.SHIP

    return board

def main():
    def hidden_board(board):
        new_board = []
        for row in board:
            new_row = []
            for cell in row:
                if cell == helper.SHIP:
                    new_row.append(helper.WATER)
                else:
                    new_row.append(cell)
            new_board.append(new_row)
        return new_board

    def has_ships(board):
        for row in board:
            for cell in row:
                if cell == helper.SHIP:
                    return True
        return False

    while True:
        player_board = create_player_board(helper.NUM_ROWS,
                                           helper.NUM_COLUMNS,
                                           helper.SHIP_SIZES)
        computer_board = create_computer_board(helper.NUM_ROWS,
                                               helper.NUM_COLUMNS,
                                               helper.SHIP_SIZES)

        game_over = False
        while not game_over:
            # Showing the boards at the start of each round
            helper.show_board(player_board, hidden_board(computer_board))

            # Getting a valid target from the player
            while True:
                target_input = helper.get_input('Enter target for torpedo: ')
                if target_input is None:
                    target_input = ''
                if not helper.is_cell_name(target_input):
                    helper.show_msg('Invalid target')
                    continue
                target_row, target_col = cell_name_to_loc(target_input)
                if (target_row < 0 or target_col < 0 or
                        target_row >= helper.NUM_ROWS or target_col >= helper.NUM_COLUMNS):
                    helper.show_msg('Invalid target')
                    continue
                if computer_board[target_row][target_col] in (helper.HIT_WATER, helper.HIT_SHIP):
                    helper.show_msg('Invalid target')
                    continue
                break  # valid target acquired

            # Choosing a random target for the computer
            available_targets = set()
            for r in range(helper.NUM_ROWS):
                for c in range(helper.NUM_COLUMNS):
                    if player_board[r][c] not in (helper.HIT_WATER, helper.HIT_SHIP):
                        available_targets.add((r, c))
            comp_row, comp_col = helper.choose_torpedo_target(
                hidden_board(player_board), available_targets)

            # Apply the player's shot
            if computer_board[target_row][target_col] == helper.SHIP:
                computer_board[target_row][target_col] = helper.HIT_SHIP
            else:
                computer_board[target_row][target_col] = helper.HIT_WATER

            # Apply the computer’s shot
            if player_board[comp_row][comp_col] == helper.SHIP:
                player_board[comp_row][comp_col] = helper.HIT_SHIP
            else:
                player_board[comp_row][comp_col] = helper.HIT_WATER

            # Checking for wins, losses or tie after both shots
            player_has = has_ships(player_board)
            computer_has = has_ships(computer_board)
            if not player_has and not computer_has:
                helper.show_board(player_board, computer_board)
                helper.show_msg("It's a tie!!")
                game_over = True
            elif not computer_has:
                helper.show_board(player_board, computer_board)
                helper.show_msg("You win!!")
                game_over = True
            elif not player_has:
                helper.show_board(player_board, computer_board)
                helper.show_msg("You lose!!")
                game_over = True

        # Asking whether to play again after the game ends
        while True:
            again = helper.get_input("Want to play again? (Y/N): ")
            if again is None:
                again = ""
            if again == 'Y' or again == 'y':
                break  # start a new game
            elif again == 'N' or again == 'n':
                return  # exit the program
            else:
                helper.show_msg("invalid answer")

if __name__ == "__main__":
    main()

