#UNFINISHED!!!

def color(string:str, n:int="0B,1R,2GR,3Y,4BL,5P,6C,7W"):
    return f"\033[3{n}m{str(string)}\033[0m"

board = {
    # 'view': [1, 2, 3, 4, 5, 6, 7],
    'row1': ["_", "_", "_", "_", "_", "_", "_"],
    'row2': ["_", "_", "_", "_", "_", "_", "_"],
    'row3': ["_", "_", "_", "_", "_", "_", "_"],
    'row4': ["_", "_", "_", "_", "_", "_", "_"],
    'row5': ["_", "_", "_", "_", "_", "_", "_"],
    'row6': ["_", "_", "_", "_", "_", "_", "_"]
}
def i(r:int='row', p:int='position'):
    """for convenience of reading, ill have to write board['row1'][0] + board['row2'][1] +... if i dont write this"""
    return board[f'row{r}'][p]

def update_side_view():
    side_view = {
        'col1': [i(1,0), i(2,0), i(3,0), i(4,0), i(5,0), i(6,0)],
        'col2': [i(1,1), i(2,1), i(3,1), i(4,1), i(5,1), i(6,1)],
        'col3': [i(1,2), i(2,2), i(3,2), i(4,2), i(5,2), i(6,2)],
        'col4': [i(1,3), i(2,3), i(3,3), i(4,3), i(5,3), i(6,3)],
        'col5': [i(1,4), i(2,4), i(3,4), i(4,4), i(5,4), i(6,4)],
        'col6': [i(1,5), i(2,5), i(3,5), i(4,5), i(5,5), i(6,5)],
        'col7': [i(1,6), i(2,6), i(3,6), i(4,6), i(5,6), i(6,6)],
    }
    return side_view

# #debug section
# print(color("Board View:", 2))
# for row in board:
#     print(f"{row}: {board[row]}")
# print(color("Side View:", 2))
# side_view_debug = update_side_view()
# for col in side_view_debug:
#     print(f"{col}: {side_view_debug[col]}")

# okay i want the pkayer to select column to place their color disc so side view is necessary
# ill have side view update with a function
# 
def printrule():
    print("two players take turns dropping colored discs into a board;")
    print("vertical 7-column, horizontal 6-row")
    print("racing to be the first to connect four discs of their color in a row")
    print("horizontally, vertically, or diagonally")

leave = "Y"
finish = False

while leave != "N":
    while finish != True:
        side_view_now = update_side_view()
        print(color("Board View:", 2))
        print(color("view: 1 2 3 4 5 6 7", 3))
        print(color("      ↓ ↓ ↓ ↓ ↓ ↓ ↓", 3))
        for row in board:
            print(f"{row}: {' '.join(board[row])}")
        # disc_placement = "row" + str(int(input("Select a Column: ")) - 1)
        disc_placement = int(input("Select a Column: ")) - 1
        print(disc_placement)
        if board['row6'][disc_placement] == "_":
            print('no one placed disc on bottom row')
            board['row6'][disc_placement] = color("O", 2)
        elif board['row5'][disc_placement] == "_":
            print('no one placed disc on bottom row')
            board['row5'][disc_placement] = color("O", 2)
        elif board['row4'][disc_placement] == "_":
            print('no one placed disc on bottom row')
            board['row4'][disc_placement] = color("O", 2)
        elif board['row3'][disc_placement] == "_":
            print('no one placed disc on bottom row')
            board['row3'][disc_placement] = color("O", 2)
        elif board['row2'][disc_placement] == "_":
            print('no one placed disc on bottom row')
            board['row2'][disc_placement] = color("O", 2)
        elif board['row1'][disc_placement] == "_":
            print('no one placed disc on bottom row')
            board['row1'][disc_placement] = color("O", 2)
        else:
            print("Column Full!")

    





    leave = input("go again?\n(Y/N): ").capitalize()
