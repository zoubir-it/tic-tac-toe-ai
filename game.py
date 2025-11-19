"""
Advanced Tic Tac Toe Game
Features: Player vs Player and Player vs AI with Minimax algorithm
"""

# Game state variables
board = [" " for _ in range(9)]
current_player = "X"
pieces_placed = {"X": 0, "O": 0}
max_pieces = 3

def print_board():
    """
    Display the current game board in terminal
    Shows 3x3 grid with separators
    """
    print("\n")
    for i in range(3):
        row = board[i*3:(i + 1)*3]
        print(" | ".join(row))
        if i < 2:
            print("--+---+--")
    print("\n")

def check_winner(player):
    """
    Check if the specified player has won the game
    Returns True if player has 3 in a row
    """
    # All possible winning combinations in 3x3 grid
    win_conditions = [
        [0, 1, 2], [0, 3, 6], [0, 4, 8], [1, 4, 7], 
        [2, 4, 6], [2, 5, 8], [3, 4, 5], [6, 7, 8]
    ]
    
    # Check each winning condition
    for condition in win_conditions:
        if board[condition[0]] == board[condition[1]] == board[condition[2]] == player:
            return True
    return False

def play_against_ai():
    """
    Player vs AI game mode
    Uses Minimax algorithm for optimal AI moves
    """
    global board, current_player, pieces_placed, max_pieces
    
    def minimax(board, depth, is_maximizing):
        """
        Minimax algorithm for AI decision making
        Evaluates all possible moves and chooses the best one
        """
        # Terminal states
        if check_winner("O"):  # AI wins
            return 10
        if check_winner("X"):  # Player wins
            return -10
        if " " not in board:  # Draw condition
            return 0
            
        if is_maximizing:
            # AI's turn - maximize score
            best_score = -float("inf")
            for i in range(9):
                if board[i] == " ":
                    board[i] = "O"
                    score = minimax(board, depth + 1, False)
                    board[i] = " "
                    best_score = max(score, best_score)
            return best_score
        else:
            # Player's turn - minimize score
            best_score = float("inf")
            for i in range(9):
                if board[i] == " ":
                    board[i] = "X"
                    score = minimax(board, depth + 1, True)
                    board[i] = " "
                    best_score = min(score, best_score)
            return best_score
    
    def computer_best_move_phase_one():
        """
        Find the best move for AI during piece placement phase
        Uses minimax to evaluate all possible moves
        """
        best_score = -float("inf")
        move = None
        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(board, 0, False)
                board[i] = " "
                if score > best_score:
                    best_score = score
                    move = i
        return move

    # Phase 1: Piece Placement
    while pieces_placed["X"] < max_pieces or pieces_placed["O"] < max_pieces:
        print_board()
        if current_player == "X":
            # Human player's turn
            move = input(f"Player {current_player} choose position (1-9): ")
            if not move.isdigit() or not 1 <= int(move) <= 9:
                print("Invalid option")
                continue  
            move = int(move) - 1
            if board[move] != " ":
                print("That spot is already taken, choose an empty one")
                continue
        else:
            # AI's turn
            move = computer_best_move_phase_one()
            print(f"Computer placed at position {move + 1}")
        
        board[move] = current_player
        pieces_placed[current_player] += 1
        
        if check_winner(current_player):
            print_board()
            print(f"Player {current_player} wins!")
            return 
        
        current_player = "O" if current_player == "X" else "X"

    # Phase 2: Piece Movement
    print_board()
    print("All pieces placed, now moving to the movement phase")
    
    def computer_best_move_phase_two():
        """
        Find the best move for AI during piece movement phase
        Evaluates all possible piece movements
        """
        best_score = -float("inf")
        best_move = (None, None)
        
        computer_pieces = [i for i, v in enumerate(board) if v == "O"]
        empty_spots = [i for i, v in enumerate(board) if v == " "]
        
        for old_pos in computer_pieces:
            for new_pos in empty_spots:
                # Simulate move
                board[old_pos] = " "
                board[new_pos] = "O"
                score = minimax(board, 0, False)
                # Undo simulation
                board[new_pos] = " "
                board[old_pos] = "O"
                
                if score > best_score:
                    best_score = score
                    best_move = (old_pos, new_pos)
        
        old_pos, new_pos = best_move
        board[old_pos] = " "
        board[new_pos] = "O"
        print(f"Computer moved from {old_pos + 1} to {new_pos + 1}")
        
    while True:
        print_board()
        if current_player == "X":
            # Human player's movement turn
            while True:
                old_pos = input(f"Player {current_player} choose your piece to move (1-9): ")
                if not old_pos.isdigit() or not 1 <= int(old_pos) <= 9:
                    print("Invalid, try again")
                    continue
                old_pos = int(old_pos) - 1
                if board[old_pos] != "X":
                    print("You must choose your own piece")
                    continue 
                break
            
            while True:
                new_pos = input(f"Player {current_player} choose new position (1-9) for your piece: ")
                if not new_pos.isdigit() or not 1 <= int(new_pos) <= 9:
                    print("Invalid, try again")
                    continue
                new_pos = int(new_pos) - 1
                if board[new_pos] != " ":
                    print("That spot is already taken")
                    continue 
                break
            
            board[old_pos] = " "
            board[new_pos] = "X"
        else:
            # AI's movement turn
            computer_best_move_phase_two()
        
        if check_winner(current_player):
            print_board()
            print(f"Player {current_player} wins!")
            break
        
        current_player = "O" if current_player == "X" else "X"

def play_with_friend():
    """
    Player vs Player game mode
    Two players take turns on the same device
    """
    global board, current_player, pieces_placed, max_pieces
    
    # Phase 1: Piece Placement
    while pieces_placed["X"] < max_pieces or pieces_placed["O"] < max_pieces:
        print_board()
        move = input(f"Player {current_player} choose position (1-9): ")
        if not move.isdigit() or not 1 <= int(move) <= 9:
            print("Invalid option")
            continue  
        move = int(move) - 1
        if board[move] != " ":
            print("That spot is already taken")
            continue 
        board[move] = current_player
        pieces_placed[current_player] += 1
        if check_winner(current_player):
            print_board()
            print(f"Player {current_player} wins!")
            break
        current_player = "O" if current_player == "X" else "X"
    
    # Phase 2: Piece Movement
    print_board()
    print("All pieces placed, now moving to the movement phase")
    
    while True:
        print_board()
        # Select piece to move
        while True:
            old_pos = input(f"Player {current_player} choose your piece to move (1-9): ")
            if not old_pos.isdigit() or not 1 <= int(old_pos) <= 9:
                print("Invalid, try again")
                continue 
            old_pos = int(old_pos) - 1
            if board[old_pos] != current_player:
                print("You must choose your own piece")
                continue 
            break 
        
        # Select new position
        while True:
            new_pos = input(f"Player {current_player} choose new position (1-9) for your piece: ")
            if not new_pos.isdigit() or not 1 <= int(new_pos) <= 9:
                print("Invalid, try again")
                continue
            new_pos = int(new_pos) - 1
            if board[new_pos] != " ":
                print("That spot is already taken, choose an empty spot")
                continue 
            break 
        
        # Execute move
        board[old_pos] = " "
        board[new_pos] = current_player
        
        if check_winner(current_player):
            print_board()
            print(f"Player {current_player} wins!")
            break
        
        current_player = "O" if current_player == "X" else "X"

# Main game loop
while True:
    print("========== Tic Tac Toe Game ==========")
    print("1: Play Against AI")
    print("2: Play With Friend")
    print("3: Exit")
    print("=" * 39)
    choice = input("Choose option (1-3): ")
    
    if choice == "1":
        play_against_ai()
    elif choice == "2":
        play_with_friend()
    elif choice == "3":
        break
    else:
        print("Invalid choice, try again")

    # Reset game state for new game
    board = [" " for _ in range(9)]
    current_player = "X"
    pieces_placed = {"X": 0, "O": 0}
