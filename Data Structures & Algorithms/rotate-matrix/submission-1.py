class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # copied = [row[:] for row in matrix]
        # n = len(matrix) 
        # for i in range(n):
        #     for j in range(n):
        #         matrix[i][j] = copied[n-j-1][i]
        n = len(matrix)
        for i in range(n):
            for j in range(i+1,n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        for i in range(n):
            matrix[i].reverse()

                # in[0][0] = out[2][0]
                # in[0][1] = out[1][0]
                # in[0][2] = out[0][0]
                # in[1][0] = out[2][1]
                # in[1][1] = out[1][1]
                # in[1][2] = out[0][1]
                # in[2][0] = out[2][2]
                # in[2][1] = out[1][2]
                # in[2][2] = out[0][2]       
