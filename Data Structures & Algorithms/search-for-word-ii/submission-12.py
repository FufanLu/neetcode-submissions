class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        root = TrieNode()
        for w in words:
            curr = root
            for c in w:
                if c not in curr.children:
                    curr.children[c] = TrieNode()
                curr = curr.children[c]

            curr.word = w

        ans = []
        m = len(board)
        n = len(board[0])
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        def dfs(x, y, node):
            if x < 0 or x >= m or y < 0 or y >= n:
                return

            if board[x][y] not in node.children:
                return

            if board[x][y] == '#':
                return

            c = board[x][y]
            board[x][y] = '#'
            child = node.children[c]
            if child.word:
                ans.append(child.word)
                child.word = None
            

            for dx, dy in directions:
                dfs(dx + x, dy + y, child)

            board[x][y] = c
            if not child.children and not child.word:
                del node.children[c]

        for i in range(m):
            for j in range(n):
                dfs(i, j, root)

        return ans
            



        