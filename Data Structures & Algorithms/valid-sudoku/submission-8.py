class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = defaultdict(set)
        col = defaultdict(set)
        box = defaultdict(set)


        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == '.':
                    continue

                else:
                    num = board[i][j]
                    if num in row[i] or num in col[j] or num in box[(i // 3, j // 3)]:
                        return False

                    else:
                        row[i].add(num)
                        col[j].add(num)
                        box[(i // 3, j // 3)].add(num)

        return True
        