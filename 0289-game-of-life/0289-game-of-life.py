class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        rows, cols = len(board), len(board[0])
        
    
        for i in range(rows):
            for j in range(cols):
                live = 0
                for ni in range(max(0, i - 1), min(rows, i + 2)):
                    for nj in range(max(0, j - 1), min(cols, j + 2)):
                        if (ni, nj) != (i, j) and board[ni][nj] > 0:
                            live += 1  
                if board[i][j] == 1 and (live < 2 or live > 3):
                    board[i][j] = 2   
                elif board[i][j] == 0 and live == 3:
                    board[i][j] = -1   # dead -> alive
      
        for i in range(rows):
            for j in range(cols):
                if board[i][j] == 2:
                    board[i][j] = 0
                elif board[i][j] == -1:
                    board[i][j] = 1