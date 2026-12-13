class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        lower,upper,mid = 0 , len(matrix)-1, (len(matrix)-1)//2
        left,right,mida = 0,len(matrix[mid])-1 , (len(matrix[mid])-1) //2

        while lower <=upper:
            if matrix[mid][left] == target or matrix[mid][right] == target or matrix[mid][mida] == target:
                return True
            elif matrix[mid][left]< target and target < matrix[mid][right]:
                if target < matrix[mid][mida] :
                    right = mida-1
                    mida = (left+right )//2
                elif target > matrix[mid][mida]:
                    left = mida+1
                    mida = (left+right )//2

                else :
                    return False 
            else:
                if  target <matrix[mid][left]:
                    upper = mid -1
                    mid = (lower + upper) //2
                elif target > matrix[mid][right]:
                    lower = mid + 1
                    mid = (lower + upper) //2
                else :
                    return False
        return False