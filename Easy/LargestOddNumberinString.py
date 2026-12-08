class Solution(object):
    def largestOddNumber(self, num):
        """
        :type num: str
        :rtype: str
        """

        for i in range(len(num) -1, -1, -1):
            if int(num[i]) % 2 != 0:
                return num[:i+1]

        return ""

solution = Solution()

print(solution.largestOddNumber("52"))
print(solution.largestOddNumber("4206"))
print(solution.largestOddNumber("35427"))