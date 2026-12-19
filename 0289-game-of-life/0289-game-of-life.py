class Solution:
    def gameOfLife(self, board: list[list[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        row, col = len(board), len(board[0])
        copy_board = [row[:] for row in board]

        for i in range(row):
            for j in range(col):
                live_neig = 0 

                for ni in range(max(0,i-1), min(row, i +2)):
                    for nj in range(max(0,j-1), min(col, j+2)):
                        if (ni, nj) != (i, j) and copy_board[ni][nj] ==1:
                            live_neig +=1
                            
                if copy_board[i][j] == 1 and (live_neig < 2 or live_neig > 3):
                    board[i][j] = 0

                elif copy_board[i][j] == 0 and live_neig == 3:
                    board[i][j] = 1

        