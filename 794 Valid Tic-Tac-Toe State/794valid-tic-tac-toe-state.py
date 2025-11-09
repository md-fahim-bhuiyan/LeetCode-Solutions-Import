class Solution:
    def validTicTacToe(self, board: list[str]) -> bool:
        # Flatten board and count X, O
        s = "".join(board)
        x_count, o_count = s.count("X"), s.count("O")

        # Rule 1: X starts first and can only have at most 1 more than O
        if not (x_count == o_count or x_count == o_count + 1):
            return False

        def win(ch):
            for i in range(3):
                if all(board[i][j] == ch for j in range(3)):  # row
                    return True
                if all(board[j][i] == ch for j in range(3)):  # column
                    return True
            if all(board[i][i] == ch for i in range(3)):      # diagonal
                return True
            if all(board[i][2 - i] == ch for i in range(3)):  # anti-diagonal
                return True
            return False

        x_win = win('X')
        o_win = win('O')

        # Rule 2: both cannot win
        if x_win and o_win:
            return False
        # Rule 3: if X wins, must have one more X
        if x_win and x_count != o_count + 1:
            return False
        # Rule 4: if O wins, must have equal X and O
        if o_win and x_count != o_count:
            return False

        return True
