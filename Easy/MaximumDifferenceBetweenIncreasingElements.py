
class Solution(object):
    def maximumDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        max_diff = -1
        min_value = nums[0]

        for i in range(1, len(nums)):
            if nums[i] > min_value:
                diff = nums[i] - min_value
                max_diff = max(max_diff, diff)

            min_value = nums[i]

        return max_diff

solution = Solution()

print(solution.maximumDifference([7,1,5,4]))
print(solution.maximumDifference([9,4,3,2]))
print(solution.maximumDifference([1,5,2,10]))