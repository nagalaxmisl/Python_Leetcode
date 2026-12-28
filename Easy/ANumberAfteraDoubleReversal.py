class Solution(object):
    def isSameAfterReversals(self, num):
        """
        :type num: int
        :rtype: bool
        """
        reversed1 = int(str(num)[::-1])
        reversed2 = int(str(reversed1)[::-1])

        return num == reversed2

solution = Solution()

print(solution.isSameAfterReversals(526))
print(solution.isSameAfterReversals(1800))
print(solution.isSameAfterReversals(0))