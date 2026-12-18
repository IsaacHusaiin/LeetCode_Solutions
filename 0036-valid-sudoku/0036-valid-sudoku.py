class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        seen_row = [set() for _ in range(9)]
        seen_col = [set() for _ in range(9)]
        seen_box = [set() for _ in range(9)]
    

        for row in range(len(board)):
            for col in range(len(board)):
                box_formula = (row // 3) * 3 + (col // 3)
                if board[row][col] == ".":
                    continue
                elif (board[row][col]  in seen_row[row] or board[row][col]  in seen_col[col] or board[row][col]  in seen_box[box_formula]):
                    return False 
                else:
                    seen_row[row].add(board[row][col])
                    seen_col[col].add(board[row][col])
                    seen_box[box_formula].add(board[row][col])
        return True
