class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        copied = [row[:] for row in matrix]
        n = len(matrix) 
        for i in range(n):
            for j in range(n):
                matrix[i][j] = copied[n-j-1][i]
       
