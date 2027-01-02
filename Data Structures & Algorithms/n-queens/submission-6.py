class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

        board = [['.'] * n for _ in range(n)]
        ans = []


        def isvalid(x, y):

            for i in range(x):
                if board[i][y] == 'Q':
                    return False

                a = i
                b = x + y - a

                if b < n and board[a][b] == 'Q':
                    return False

                a = i
                b = y - x + a
                if 0 <= b and board[a][b] == 'Q':
                    return False

            return True

        def backTracking(row):
            if row == n:
                ans.append([''.join(r) for r in board])
                return

            for i in range(n):
                if isvalid(row, i):
                    board[row][i] = 'Q'
                    backTracking(row + 1)
                    board[row][i] = '.'

        backTracking(0)

        return ans
                
