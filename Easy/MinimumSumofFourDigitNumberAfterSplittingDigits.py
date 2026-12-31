class Solution(object):
    def minimumSum(self, num):
        """
        :type num: int
        :rtype: int
        """

        digits = sorted(str(num))

        num1 = int(digits[0] + digits[2])
        num2 = int(digits[1] + digits[3])

        return num1 + num2

solution = Solution()

print(solution.minimumSum(2932))
print(solution.minimumSum(4009))