class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        ROWS, COLS = 9, 9
        cols = defaultdict(set)
        rows =  defaultdict(set)
        squares = defaultdict(set)

        for i in range(ROWS):
            for j in range(COLS):
                if board[i][j] == ".":
                    continue
                if(
                    board[i][j] in cols[i] or
                    board[i][j] in rows[j] or
                    board[i][j] in squares[(i//3, j//3)]
                ):
                    return False
                cols[i].add(board[i][j])
                rows[j].add(board[i][j])
                squares[(i//3, j//3)].add(board[i][j])
        return True