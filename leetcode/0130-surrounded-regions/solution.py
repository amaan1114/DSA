# Runtime: 43 ms
# Memory: 31.7 MB


from collections import deque

class Solution:

    def solve(self, board: list[list[str]]) -> None:

        if not board or not board[0]:
            return

        def checkCorrect(change):
            for i, j in change:
                if (i == 0 or j == 0 or
                    i == len(board) - 1 or
                    j == len(board[0]) - 1):
                    return False
            return True

        visited = set()

        for i in range(len(board)):
            for j in range(len(board[0])):

                if board[i][j] == 'O' and (i, j) not in visited:

                    change = set()
                    dq = deque([(i, j)])
                    visited.add((i, j))

                    while dq:

                        x, y = dq.popleft()
                        change.add((x, y))

                        # Down
                        if x + 1 < len(board) and board[x+1][y] == 'O':
                            if (x+1, y) not in visited:
                                visited.add((x+1, y))
                                dq.append((x+1, y))

                        # Up
                        if x - 1 >= 0 and board[x-1][y] == 'O':
                            if (x-1, y) not in visited:
                                visited.add((x-1, y))
                                dq.append((x-1, y))

                        # Right
                        if y + 1 < len(board[0]) and board[x][y+1] == 'O':
                            if (x, y+1) not in visited:
                                visited.add((x, y+1))
                                dq.append((x, y+1))

                        # Left
                        if y - 1 >= 0 and board[x][y-1] == 'O':
                            if (x, y-1) not in visited:
                                visited.add((x, y-1))
                                dq.append((x, y-1))

                    if checkCorrect(change):
                        for x, y in change:
                            board[x][y] = 'X'
