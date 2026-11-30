class Solution(object):
    def checkOnesSegment(self, s):
        """
        :type s: str
        :rtype: bool
        """

        return "01" not in s

solution = Solution()

print(solution.checkOnesSegment("1001"))
print(solution.checkOnesSegment("110"))