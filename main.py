from board import Board, FULL, BLACK, WHITE, initial_board, print_boards
from node import Node
from agent import Agent

def base_test(black_root, white_root):
    a = black_root.board.copy()
    a.set(2, 3)
    a.set(3, 3)
    child_a = black_root.add_child(a)

    b = black_root.board.copy()
    b.clear(3, 4)
    child_b = black_root.add_child(b)

    c = a.copy()
    c.set(2, 2)
    c.set(5, 5)
    grandchild = child_a.add_child(c)

    print("find(c) is grandchild:", black_root.find(c) is grandchild)
    print("find(empty board):", black_root.find(Board(BLACK)))
    print("parent(grandchild) is child_a:", black_root.parent(grandchild) is child_a)
    print("parent(child_b) is root:", black_root.parent(child_b) is black_root)
    print("parent(root):", black_root.parent(black_root))
    print("inorder piece counts:", [n.board.count() for n in black_root.collect_inorder()])
    print("max:", black_root.max(), "->", black_root.max().board.count())
    print("min:", black_root.min(), "->", black_root.min().board.count())
    print("black bitboard:")
    black_root.board.show()
    print("white bitboard:")
    white_root.board.show()

def manual_mode(black, white):
    turn = BLACK
    while True:
        print_boards(black.bits, white.bits)
        text = input("B> " if turn == BLACK else "W> ").strip().lower()
        if text == "q":
            return
        if len(text) != 2 or text[0] not in "abcdefgh" or text[1] not in "12345678":
            print("bad square")
            continue
        row = int(text[1]) - 1
        col = "abcdefgh".index(text[0])
        if black.get(row, col) or white.get(row, col):
            print("occupied")
            continue
        if turn == BLACK:
            black.set(row, col)
            turn = WHITE
        else:
            white.set(row, col)
            turn = BLACK

def battle(black, white):
    #white goes first
    turn = 1
    while black.root.board.count() + white.root.board.count() != FULL:
        if turn:
            print("white's turn")
            white.play()
        else:
            print("black's turn")
            black.play()
        print(black.root.board.bits, white.root.board.bits)
        print()
#============================================================================#
def main():
    black_root = Node(initial_board(BLACK))
    white_root = Node(initial_board(WHITE))

    print("combined:")
    print_boards(black_root.board.bits, white_root.board.bits)
    print()

    b_agent = Agent(white_root, black_root)
    w_agent = Agent(black_root, white_root)
    battle(b_agent, w_agent)
    
if __name__ == "__main__":
    main()
