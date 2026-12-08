class Solution(object):
    def findRotation(self, mat, target):
        """
        :type mat: List[List[int]]
        :type target: List[List[int]]
        :rtype: bool
        """

        for _ in range(4):

            if mat == target:
                return True

            mat = [list(row) for row in zip(*mat[::-1])]

        return False

solution = Solution()

print(solution.findRotation(mat = [[0,1],[1,0]], target = [[1,0],[0,1]]))
print(solution.findRotation(mat = [[0,1],[1,1]], target = [[1,0],[0,1]]))
print(solution.findRotation([[0,0,0],[0,1,0],[1,1,1]], target = [[1,1,1],[0,1,0],[0,0,0]]))