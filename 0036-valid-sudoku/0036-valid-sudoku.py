class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        seen_row = [set() for _ in range(9)]
        seen_col = [set() for _ in range(9)]
        seen_box = [set() for _ in range(9)]
        
    

        for row in range(len(board)):
            for col in range(len(board)):
                val = board[row][col]
                box_formula = (row // 3) * 3 + (col // 3)

                
                if val == ".":
                    continue
                elif (val  in seen_row[row] or val  in seen_col[col] or val  in seen_box[box_formula]):
                    return False 
                else:
                    seen_row[row].add(val)
                    seen_col[col].add(val)
                    seen_box[box_formula].add(val)
        return True
