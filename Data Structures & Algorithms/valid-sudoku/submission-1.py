class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [0] * 9
        cols = [0] * 9
        cels = [[0, 0, 0] for _ in range(0, 3)]
        for i in range(0, 9):
            for j in range(0, 9):
                if board[i][j] != '.':
                    v = 1 << int(board[i][j])
                    if bool(rows[i] & v):
                        return False;
                    if bool(cols[j] & v):
                        return False;
                    if bool(cels[i//3][j//3] & v):
                        return False
                    rows[i] |= v
                    cols[j] |= v
                    cels[i//3][j//3] |= v
        return True
