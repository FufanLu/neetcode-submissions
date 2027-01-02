class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        col_set = set()
        left_diagonal = set()
        right_diagonal = set()

        board = [['.'] * n for _ in range(n)]
        ans = []

        def backTracking(row):
            if row == n:
                ans.append([''.join(r) for r in board])
                return

            for col in range(n):
                if row - col not in left_diagonal and col not in col_set and row + col not in right_diagonal:
                    board[row][col] = 'Q'
                    col_set.add(col)
                    left_diagonal.add(row - col)
                    right_diagonal.add(row + col)
                    backTracking(row + 1)
                    board[row][col] = '.'
                    col_set.remove(col)
                    left_diagonal.remove(row - col)
                    right_diagonal.remove(row + col)

        backTracking(0)
        return ans


        