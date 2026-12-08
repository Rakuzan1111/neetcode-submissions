class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        map_row = {}
        map_col = {0: [], 1: [], 2: [], 3: [], 4: [], 5: [], 6: [], 7: [], 8: []}
        map_square = {0: [], 1: [], 2: [], 3: [], 4: [], 5: [], 6: [], 7: [], 8: []}
        for i in range(len(board)):
            for j in range(len(board[i])):
                
                if board[i][j] in map_row and board[i][j] != ".":
                    return False
                else:
                    map_row[board[i][j]] = 1
                    
                if board[i][j] != ".":
                    map_col[j].append(board[i][j])
                    map_square[(i//3) * 3 + (j//3)].append(board[i][j])
                
                
            map_row = {}
        
        for col in map_col.values():
            if len(set(col)) != len(col):
                return False

        for square in map_square.values():
            if len(set(square)) != len(square):
                return False
        return True


        
        

                
