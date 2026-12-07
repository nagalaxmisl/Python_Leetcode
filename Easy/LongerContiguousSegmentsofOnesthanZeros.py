class Solution(object):
    def checkZeroOnes(self, s):
        """
        :type s: str
        :rtype: bool
        """

        ones = 0
        zeros = 0
        max_ones = 0
        max_zeros = 0

        for ch in s:
            if ch == '1':
                ones += 1
                zeros = 0
                max_ones = max(max_ones, ones)

            else:
                ones = 0
                zeros += 1
                max_zeros = max(max_zeros, zeros)

        return max_ones > max_zeros

solution = Solution()

print(solution.checkZeroOnes("1101"))
print(solution.checkZeroOnes("111000"))
print(solution.checkZeroOnes("110100010"))