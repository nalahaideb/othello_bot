BLACK = 0
WHITE = 1

SIZE = 8
FULL = (1 << (SIZE * SIZE)) - 1

def bit(row, col):
    return 1 << (row * SIZE + col)

def search_dir(start, step):
    squares = []
    if not 0 <= start < SIZE * SIZE or step == 0:
        return squares
    prev = start
    pos = start + step
    while 0 <= pos < SIZE * SIZE and abs(pos % SIZE - prev % SIZE) <= 1:
        squares.append(pos)
        prev = pos
        pos += step
    return squares

def _print_grid(symbol_at):
    border = "  +" + "---+" * SIZE
    print("    " + "   ".join("abcdefgh"[:SIZE]))
    print(border)
    for row in range(SIZE):
        cells = " | ".join(symbol_at(row, col) for col in range(SIZE))
        print(f"{row + 1} | {cells} |")
        print(border)

def print_bitboard(bitboard, piece="B"):
    _print_grid(lambda row, col: piece if bitboard & bit(row, col) else " ")

def print_boards(black, white):
    def symbol_at(row, col):
        mask = bit(row, col)
        is_black = bool(black & mask)
        is_white = bool(white & mask)
        if is_black and is_white:
            raise Exception("COLLIDING POSITIONS AT:", mask)
        if is_black:
            return "B"
        if is_white:
            return "W"
        return " "

    _print_grid(symbol_at)

class Board:
    def __init__(self, color, bits=0):
        self.color = color
        self.bits = bits & FULL

    def count(self):
        return self.bits.bit_count()

    def get(self, row, col):
        return bool(self.bits & bit(row, col))

    def set(self, row, col):
        self.bits |= bit(row, col)

    def clear(self, row, col):
        self.bits &= ~bit(row, col)

    def show(self):
        symbol = "B" if self.color == BLACK else "W"
        print_bitboard(self.bits, symbol)

    def copy(self):
        return Board(self.color, self.bits)

    def __eq__(self, other):
        if not isinstance(other, Board):
            return NotImplemented
        return self.color == other.color and self.bits == other.bits

    def __repr__(self):
        name = "B" if self.color == BLACK else "W"
        return f"Board(color={name}, bits={self.bits:#018x})"

def initial_board(color):
    if color == BLACK:
        return Board(BLACK, bit(3, 4) | bit(4, 3))
    return Board(WHITE, bit(3, 3) | bit(4, 4))
