# Tic-tac-toe game
if __name__ == "__main__":

    # Start a new round of Tic-tac-toe
    print("Welcome to a new round of Tic-Tac-Toe!")

    #Starting point of the board
    a, b, c, d, e, f, g, h, k = "a", "b", "c", "d", "e", "f", "g", "h", "k"
    board_list = [[a,b,c],[d,e,f],[g,h,k]]
    positions = {"a": (0, 0), "b": (0, 1), "c": (0, 2), "d": (1, 0), "e": (1, 1), "f": (1, 2), "g": (2, 0), "h": (2, 1), "k": (2, 2),}

    # Function for displaying the board
    def board_display():
        print(board_list[0])
        print(board_list[1])
        print(board_list[2])
        return board_list
    
    print("here is your playboard")
    board_display()

    #Introduce player1
    def player1():
        print("Player 1, please choose if you want to play as x or o")
        p1 = input()
        if p1 == "x" or p1 == "o":
            return p1
        else:
            print("Please choose the right character x or o")
            p1 = input()
            if p1 == "x" or p1 == "o":
                return p1

    p1=player1()

    #Assign symbol to the second player
    def player2():
        if p1=="x":
            p2="o"
        else:
            p2="x"
        return p2
    
    p2=player2()

    #Show what Player1 chose
    print(f"Player 1 chose:", p1, ". The Player 2 plays with", p2)


    #Game entry
    def take_turn1():
        slot = input()
        row, col = positions[slot]
        board_list[row][col] = p1
        return board_list
    
    def take_turn2():
        slot = input()
        row, col = positions[slot]
        board_list[row][col] = p2
        return board_list
    

    #Check win 
    def check_win():
        if board_list[0][0] == board_list[0][1] == board_list[0][2] or board_list[1][0] == board_list[1][1] == board_list[1][2] or board_list[2][0] == board_list[2][1] == board_list[2][2] or board_list[0][0] == board_list[1][0] == board_list[2][0] or board_list[0][1] == board_list[1][1] == board_list[2][1] or board_list[0][2] == board_list[1][2] == board_list[2][2] or board_list[0][0] == board_list[1][1] == board_list[2][2] or board_list[0][2] == board_list[1][1] == board_list[2][0]:
            return True
        else:
            return False
    
    check_win()

    #Game cycle 
    while any(cell in "abcdefghk" for row in board_list for cell in row):
        print("Player 1, choose a slot between a and k")
        take_turn1()
        if check_win() == True: 
            print("You won!")
            break
        else:
            print("Player 2, choose a slot between a and k")
            board_display()
            take_turn2()
            if check_win() == True: 
                print("You won!")
                break
            else:
                continue
    print("It's a draw!")

    


