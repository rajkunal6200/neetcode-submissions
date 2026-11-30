from typing import List

class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:

        cols = set()
        posDiag = set()
        negDiag = set()

        result = []
        board = [["."] * n for _ in range(n)]

        def dfs(r):

            if r == n:
                result.append(["".join(row) for row in board])
                return

            for c in range(n):

                if (c in cols or
                    r + c in posDiag or
                    r - c in negDiag):
                    continue

                # Choose
                cols.add(c)
                posDiag.add(r + c)
                negDiag.add(r - c)
                board[r][c] = "Q"

                # Explore
                dfs(r + 1)

                # Undo
                cols.remove(c)
                posDiag.remove(r + c)
                negDiag.remove(r - c)
                board[r][c] = "."

        dfs(0)
        return result