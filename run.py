from colorama import Fore, Back, Style

import os
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
def setup():
    print(Fore.MAGENTA, end="")
    print('Welcome to Tic Tac Toe!')
    print('Player X goes first')
    print("enter your moves in the format 'A1', 'B2', etc.")
    print("Good luck!")
    print(Style.RESET_ALL, end="")
def info():
    print(Fore.MAGENTA, end="")

    print("enter your moves in the format 'A1', 'B2', etc.")
    print(Style.RESET_ALL, end="")  
def clear_info():
    clear_screen()
    info()
boardM = {'A1':' ', 'B1':' ', 'C1':' ',
         'A2':' ', 'B2':' ', 'C2':' ',
         'A3':' ', 'B3':' ', 'C3':' '}
def set_smallBoard():
    global board
    board = {'A1':' ', 'B1':' ', 'C1':' ',
            'A2':' ', 'B2':' ', 'C2':' ',
            'A3':' ', 'B3':' ', 'C3':' '}
set_smallBoard()

def printBoard(data):
    for pos in data:
        if pos == 'A1':
            print('  A B C')
            print('1 ', end='')
        if pos == 'A2':
            print('2 ', end='')
        if pos == 'A3':
            print('3 ', end='')
        if 'A' in pos or 'B' in pos:
            print(data[pos] + '|', end='')
        elif pos == 'C3':
            print(data[pos])
        elif 'C' in pos:
            print(data[pos])
            print('  -+-+-')

#Go back and forth between asking players for their moves
def wincheck(board):
    # rows
    for row in ['1', '2', '3']:
        if board['A' + row] == board['B' + row] == board['C' + row] != ' ':
            return True

    # columns
    for col in ['A', 'B', 'C']:
        if board[col + '1'] == board[col + '2'] == board[col + '3'] != ' ':
            return True

    # diagonals
    if board['A1'] == board['B2'] == board['C3'] != ' ':
        return True
    if board['A3'] == board['B2'] == board['C1'] != ' ':
        return True

    return False
def check_draw(board):
    if " " in board.values():
        return False
    return True
#Stops when a win is detected
def smallBoard():
    print(Fore.YELLOW, end="")
    print("win the small board to win the square")
    while 1==1:
        printBoard(board)
        #Xmove
    
        #if player move is not in board, don't make the move
    
        while 1==1: 
            print('Player X choose your coordinate: ')
            Xmove = input()
            if Xmove not in board:
                print('Invalid move')
                continue
            if board[Xmove] == 'O' or board[Xmove] == 'X':
                print('Invalid move')
                continue
        

            board[Xmove] = 'X'
            break


        printBoard(board)
        if wincheck(board):
                printBoard(board)
                print('Game Over, X wins')
                set_smallBoard()
                print(Fore.BLUE, end="")
                return "X"
                break
        if check_draw(board):
            printBoard(board)
            print('Draw')
            set_smallBoard()
            print(Fore.BLUE, end="")
            return 'D'
            break

    #Omove

        while 1==1:
            print('Player O choose your coordinate: ')
            Omove = input()

            if Omove not in board:
                print('Invalid move')
                continue
            if board[Omove] == 'X' or board[Omove] == 'O':
                print('Invalid move')
                continue
            
            
            board[Omove] = 'O'
            break


        if wincheck(board):
            printBoard(board)
            print('Game Over, O wins')
            set_smallBoard()
            print(Fore.BLUE, end="")
            return "O"
            break
        if check_draw(board):
            printBoard(board)
            print('Draw')
            set_smallBoard()
            print(Fore.BLUE, end="")
            return 'D'
            break

def run():
    setup()
    while 1==1:
        print(Fore.BLUE, end="")
        printBoard(board)
        #Xmove
    
        #if player move is not in board, don't make the move
    
        while 1==1: 
            print('Player X choose your coordinate: ')
            Xmove = input()
            if Xmove not in boardM:
                print('Invalid move')
                continue
            if boardM[Xmove] == 'O' or boardM[Xmove] == 'X':
                print('Invalid move')
                continue
        

           
            while 1==1:
                SMALLBOARD = smallBoard()
                if SMALLBOARD == "X":
                    boardM[Xmove] = 'X'
                    break
                elif SMALLBOARD == "O": 
                    boardM[Xmove] = 'O'
                    break
                

            break


        printBoard(boardM)
        if wincheck(boardM):
                printBoard(boardM)
                print('Game Over, X wins')
                return "X"
                break
        if check_draw(boardM):
            printBoard(boardM)
            print('Draw')
            return 'D'
            break

    #Omove

        while 1==1:
            print('Player O choose your coordinate: ')
            Omove = input()

            if Omove not in boardM:
                print('Invalid move')
                continue
            if boardM[Omove] == 'X' or boardM[Omove] == 'O':
                print('Invalid move')
                continue
            
            
            boardM[Omove] = 'O'
            break


        if wincheck(boardM):
            printBoard(boardM)
            print('Game Over, O wins')
            return "O"
            break
        if check_draw(boardM):
            printBoard(boardM)
            print('Draw')
            return 'D'
            break

run()