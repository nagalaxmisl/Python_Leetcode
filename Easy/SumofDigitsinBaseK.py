class Solution(object):
    def sumBase(self, n, k):
        """
        :type n: int
        :type k: int
        :rtype: int
        """

        total = 0

        while n > 0:

            remainder = n % k
            total = total + remainder
            n = n // k

        return total

solution = Solution()

print(solution.sumBase(34, 6))
print(solution.sumBase(10, 10))
