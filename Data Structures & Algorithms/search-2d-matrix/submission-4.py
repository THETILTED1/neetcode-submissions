class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        a = len(matrix)
        b = len(matrix[0])
        l, r = 0, a * b - 1
        while l < r:
            m = l + (r - l) // 2
            x, y = m // b, m % b
            if matrix[x][y] >= target:
                r = m
            else:
                l = m + 1
        
        return matrix[r // b][r % b] == target