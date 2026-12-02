class Solution(object):
    def maxAscendingSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        maximum = nums[0]
        total = nums[0]

        for i in range(1, len(nums)):
            if nums[i] > nums[i-1]:
                total += nums[i]

            else:
                total = nums[i]

            maximum = max(maximum, total)

        return maximum

solution = Solution()

print(solution.maxAscendingSum([10,20,30,5,10,50]))

print(solution.maxAscendingSum([10,20,30,40,50]))

print(solution.maxAscendingSum([12,17,15,13,10,11,12]))