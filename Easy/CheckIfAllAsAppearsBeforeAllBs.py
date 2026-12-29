class Solution(object):
    def checkString(self, s):
        """
        :type s: str
        :rtype: bool
        """

        return 'ba' not in s

solution = Solution()

print(solution.checkString("aaabbb"))
print(solution.checkString("abab"))
print(solution.checkString("bbb"))