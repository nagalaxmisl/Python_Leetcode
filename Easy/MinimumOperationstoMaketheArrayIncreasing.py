class Solution(object):
    def minOperations(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        operations = 0

        for i in range(1, len(nums)):

            if nums[i] <= nums[i-1]:
                increase = nums[i-1] - nums[i] + 1

                operations += increase

                nums[i] = nums[i-1] + 1

        return operations

solution = Solution()

print(solution.minOperations([1,1, 1]))
print(solution.minOperations([8]))
print(solution.minOperations([1,5, 2, 4, 1]))