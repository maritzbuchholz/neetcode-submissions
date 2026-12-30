class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        yIndex = -1
        xIndex = -1
        i = 0
        for element in matrix:
            if element[0] <= target <= element[-1]:
                yIndex = i
                break
            i += 1
        
        if yIndex >= 0:
            j = 0
            for element in matrix[yIndex]:
                if element == target:
                    return True
            return False
        else:
            return False