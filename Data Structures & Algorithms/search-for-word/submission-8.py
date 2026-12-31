class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m = len(board)
        n = len(board[0])
        directions = [(-1,0), (1, 0), (0, -1), (0, 1)]

        def backTracking(x, y, index):
            if index == len(word):
                return True

            if x < 0 or x >= m or y < 0 or y >=n or board[x][y] != word[index]:
                return False


            board[x][y] = '#'

            for dx, dy in directions:
                nx = dx + x
                ny = dy + y

                if backTracking(nx, ny, index + 1):
                    return True

            board[x][y] = word[index]
            return False


        for i in range(m):
            for j in range(n):
                if board[i][j] == word[0]:
                    if backTracking(i, j, 0):
                        return True

        return False
            
            


        