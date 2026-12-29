class Solution(object):
    def checkValid(self, matrix):
        n = len(matrix)

        expected = set(range(1, n + 1))

        for i in range(n):
            row_set = set()
            col_set = set()

            for j in range(n):
                row_set.add(matrix[i][j])
                col_set.add(matrix[j][i])

            if row_set != expected or col_set != expected:
                return False

        return True

solution = Solution()

print(solution.checkValid([[1,2,3],[3,1,2],[2,3,1]]))
print(solution.checkValid([[1,1,1],[1,2,3],[1,2,3]]))




