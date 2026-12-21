class Solution:
    def transpose(self, matrix: List[List[int]]) -> List[List[int]]:
        """
        we do know before hand where each index need to go, ij entry become ji entry
        also we don't need to iterate entire matri bu only the upper diagonal

        2x3
        transposed = 
        [0,0]
        [0,0]
        [0,0]
        
        """
        transposed_matrix = [[0]*len(matrix) for _ in range(len(matrix[0]))]

        for i in range(len(matrix)):
            for j in range( len(matrix[0])):
                transposed_matrix[j][i] = matrix[i][j]
               
               
        return transposed_matrix