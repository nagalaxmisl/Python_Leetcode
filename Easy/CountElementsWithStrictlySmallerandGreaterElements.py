class Solution(object):
    def countElements(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        min_num = min(nums)
        max_num = max(nums)

        count = 0

        for num in nums:
            if num != min_num and num != max_num:
                count += 1

        return count

solution = Solution()

print(solution.countElements([11,7,2,15]))
print(solution.countElements([-3,3,3,90]))
