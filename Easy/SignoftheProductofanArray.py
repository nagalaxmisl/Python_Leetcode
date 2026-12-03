class Solution(object):
    def arraySign(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        negative_count = 0

        for num in nums:

            if num == 0:
                return 0

            if num < 0:
                negative_count += 1

        if negative_count % 2 != 0:
            return -1

        else:
            return 1

solution = Solution()

print(solution.arraySign([-1,-2,-3,-4,3,2,1]))
print(solution.arraySign([1,5,0,2,-3]))
print(solution.arraySign([-1,1,-1,1,-1]))