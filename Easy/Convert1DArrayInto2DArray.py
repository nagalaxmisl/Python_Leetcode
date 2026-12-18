class Solution(object):
    def construct2DArray(self, original, m, n):
        """
        :type original: List[int]
        :type m: int
        :type n: int
        :rtype: List[List[int]]
        """

        if len(original) != m * n:
            return []

        result = []

        for i in range(m):
            row = original[i*n:(i+1)*n]
            result.append(row)

        return result

solution = Solution()

print(solution.construct2DArray(original = [1,2,3,4], m = 2, n = 2))
print(solution.construct2DArray(original = [1,2,3], m = 1, n = 3))
print(solution.construct2DArray(original = [1,2], m = 1, n = 1))
