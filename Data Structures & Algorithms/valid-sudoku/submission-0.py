class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for row in range(9):
            seen=set()
            for i in range(9):
                if board[row][i] == ".":
                    continue
                if board[row][i] in seen:
                    return False
                seen.add(board[row][i])
        for col in range(9):
            seen = set()
            for j in range(9):
                if board[j][col] == ".":
                    continue
                if board[j][col] in seen:
                    return False
                seen.add(board[j][col])
        for cube in range(9):
            seen=set()
            for i in range(3):
                for k in range(3):
                    row = (cube//3) *3+i
                    col = (cube%3 ) * 3 +k
                    if board[row][col] ==".":continue
                    if board[row][col] in seen: return False
                    seen.add(board[row][col]) 
        return True