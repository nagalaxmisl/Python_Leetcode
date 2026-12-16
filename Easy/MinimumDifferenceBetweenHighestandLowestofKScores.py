class Solution(object):
    def minimumDifference(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: int
        """

        nums.sort()

        min_diff = float('inf')

        for i in range(len(nums)-k+1):
            diff = nums[i+k-1] - nums[i]
            min_diff = min(diff, min_diff)

        return min_diff

solution = Solution()

print(solution.minimumDifference(nums = [90], k = 1))
print(solution.minimumDifference(nums = [9,4,1,7], k = 2))