class Solution(object):
    def maxProductDifference(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()

        largest_product = nums[-1] * nums[-2]
        smallest_product = nums[0] * nums[1]

        return largest_product - smallest_product

solution = Solution()

print(solution.maxProductDifference([5,6,2,7,4]))
print(solution.maxProductDifference([4,2,5,9,7,4,8]))
