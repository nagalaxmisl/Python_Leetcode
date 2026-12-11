class Solution(object):
    def isThree(self, n):
        """
        :type n: int
        :rtype: bool
        """

        root = int(n **  0.5)

        if root * root != n:
            return False

        if n < 2:
            return False

        for i in range(2, root):
            if n % i == 0:
                return False

        return True

solution = Solution()

print(solution.isThree(3))
print(solution.isThree(4))
print(solution.isThree(5))