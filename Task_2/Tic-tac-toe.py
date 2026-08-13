# ==============================================================================
# Task 2: Unbeatable Tic-Tac-Toe AI using Minimax Algorithm
# ==============================================================================
# File: Tic-tac-toe.py
# Description: A beginner-friendly command-line Tic-Tac-Toe game written in Python.
# A human player plays against an AI opponent powered by the recursive Minimax algorithm.
# ==============================================================================

import math

# Define global constants for player symbols
HUMAN = 'X'
AI = 'O'
EMPTY = ' '


def print_board(board):
    """
    Prints the current state of the 3x3 Tic-Tac-Toe board in a clean ASCII grid format.
    Also displays position reference numbers (1-9) for empty cells to guide human moves.
    """
    print("\n" + "=" * 35)
    print("           CURRENT BOARD")
    print("=" * 35)
    for row in range(3):
        # Determine what to print for each of the 3 cells in the current row
        cell1 = board[row * 3] if board[row * 3] != EMPTY else str(row * 3 + 1)
        cell2 = board[row * 3 + 1] if board[row * 3 + 1] != EMPTY else str(row * 3 + 2)
        cell3 = board[row * 3 + 2] if board[row * 3 + 2] != EMPTY else str(row * 3 + 3)

        print(f"         {cell1} | {cell2} | {cell3} ")
        if row < 2:
            print("        ---+---+---")
    print("=" * 35 + "\n")


def check_winner(board):
    """
    Evaluates the board state to check if any player has won, or if it's a tie.
    Returns:
        'O'    -> If AI has won
        'X'    -> If Human has won
        'Tie'  -> If board is full and no one won
        None   -> If the game is still ongoing
    """
    # All 8 winning combinations (rows, columns, and diagonals)
    win_conditions = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
        [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
        [0, 4, 8], [2, 4, 6]               # Diagonals
    ]

    # Check if any winning line is filled with matching non-empty symbols
    for condition in win_conditions:
        pos1, pos2, pos3 = condition
        if board[pos1] != EMPTY and board[pos1] == board[pos2] == board[pos3]:
            return board[pos1]  # Returns 'X' or 'O'

    # If there are no empty spots left, it's a tie game
    if EMPTY not in board:
        return 'Tie'

    # Game is still ongoing
    return None


# ==============================================================================
# MINIMAX ALGORITHM IMPLEMENTATION
# ==============================================================================
# The Minimax algorithm is a decision-making algorithm used in two-player,
# zero-sum games. It works by recursively exploring all possible future moves:
# - Maximizer (AI): Tries to get the highest score possible (+10).
# - Minimizer (Human): Tries to get the lowest score possible (-10).
# ==============================================================================

def minimax(board, depth, is_maximizing):
    """
    Recursive Minimax function that evaluates all possible future moves.
    
    Parameters:
        board (list): Current 9-element list representing the game board.
        depth (int): Current depth in the game tree (number of turns looked ahead).
        is_maximizing (bool): True if it's AI's turn to maximize, False if Human's turn.

    Returns:
        int: Best heuristic evaluation score for the current board state.
    """
    # Step 1: Check base cases (Terminal states: Win, Loss, or Draw)
    result = check_winner(board)
    if result == AI:
        # AI wins: Return +10 score (subtract depth so AI prefers winning in fewer turns)
        return 10 - depth
    elif result == HUMAN:
        # Human wins: Return -10 score (add depth so AI delays losing as long as possible)
        return -10 + depth
    elif result == 'Tie':
        # Tie game: Return neutral score 0
        return 0

    # Step 2: Recursive case - Branch based on whose turn it is
    if is_maximizing:
        # AI's Turn (Maximizing Player): Wants to MAXIMIZE score
        best_score = -math.inf

        # Explore all available empty positions on the board
        for i in range(9):
            if board[i] == EMPTY:
                # Make a temporary move for AI
                board[i] = AI
                # Recursively evaluate this move by switching turn to Minimizer (Human)
                score = minimax(board, depth + 1, False)
                # Undo the move (backtrack) to restore original board state
                board[i] = EMPTY
                # Update best_score to keep the maximum value found
                best_score = max(score, best_score)

        return best_score

    else:
        # Human's Turn (Minimizing Player): Wants to MINIMIZE score
        best_score = math.inf

        # Explore all available empty positions on the board
        for i in range(9):
            if board[i] == EMPTY:
                # Make a temporary move for Human
                board[i] = HUMAN
                # Recursively evaluate this move by switching turn to Maximizer (AI)
                score = minimax(board, depth + 1, True)
                # Undo the move (backtrack) to restore original board state
                board[i] = EMPTY
                # Update best_score to keep the minimum value found
                best_score = min(score, best_score)

        return best_score


def find_best_move(board):
    """
    Iterates through all valid empty positions, evaluates each move using Minimax,
    and returns the position index (0-8) that yields the highest score for the AI.
    """
    best_score = -math.inf
    best_move = -1

    # Loop over all 9 positions on the board
    for i in range(9):
        if board[i] == EMPTY:
            # Try placing AI's marker at position i
            board[i] = AI
            # Call Minimax for the next turn (Human's turn -> is_maximizing=False)
            move_score = minimax(board, 0, False)
            # Undo the temporary move
            board[i] = EMPTY

            # If this move yields a higher score than our best seen so far, pick it
            if move_score > best_score:
                best_score = move_score
                best_move = i

    return best_move


# ==============================================================================
# GAME ENGINE & USER INTERFACE
# ==============================================================================

def play_game():
    """
    Main interactive game loop for human vs AI Tic-Tac-Toe.
    """
    print("=" * 60)
    print("        WELCOME TO UNBEATABLE TIC-TAC-TOE (HUMAN vs AI)")
    print("=" * 60)
    print("Instructions:")
    print(" - You are playing as 'X'. The AI is playing as 'O'.")
    print(" - Enter a position number from 1 to 9 corresponding to the board:")
    print("     1 | 2 | 3 ")
    print("    ---+---+---")
    print("     4 | 5 | 6 ")
    print("    ---+---+---")
    print("     7 | 8 | 9 ")
    print("=" * 60)

    # Initialize empty 9-cell board
    board = [EMPTY] * 9
    current_player = HUMAN  # Human starts first

    # Continue game loop until a winner is found or board is full
    while True:
        print_board(board)
        winner = check_winner(board)

        # Check if game reached a terminal state
        if winner is not None:
            if winner == HUMAN:
                print("🎉 Congratulations! You won! (Wait, how did you beat Minimax?!)")
            elif winner == AI:
                print("🤖 AI wins! Better luck next time!")
            else:
                print("🤝 It's a draw! Well played!")
            break

        # Human Turn Execution
        if current_player == HUMAN:
            try:
                move_input = input("Your turn (X)! Choose a position (1-9): ").strip()
                
                # Check for exit command
                if move_input.lower() in ["quit", "exit"]:
                    print("Game exited. Thanks for playing!")
                    break

                move = int(move_input) - 1  # Convert 1-based input to 0-based index

                # Validate input range and spot availability
                if move < 0 or move > 8:
                    print("❌ Invalid input! Please choose a number between 1 and 9.")
                    continue
                if board[move] != EMPTY:
                    print("❌ That spot is already taken! Choose an empty spot.")
                    continue

                # Apply human move
                board[move] = HUMAN
                current_player = AI  # Switch turn to AI

            except ValueError:
                print("❌ Invalid input! Please enter a valid number from 1 to 9.")
                continue

        # AI Turn Execution
        else:
            print("🤖 AI ('O') is thinking...")
            ai_move = find_best_move(board)
            board[ai_move] = AI
            print(f"🤖 AI chose position {ai_move + 1}.")
            current_player = HUMAN  # Switch turn back to Human


# Standard Python entry point check
if __name__ == "__main__":
    play_game()
