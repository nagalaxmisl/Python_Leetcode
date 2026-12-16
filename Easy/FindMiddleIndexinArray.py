from MaximumNumberOfWordsYouCanType import solution


class Solution(object):
    def findMiddleIndex(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        total_sum = sum(nums)
        left_sum = 0

        for i in range(len(nums)):

            right_sum = total_sum - left_sum - nums[i]

            if right_sum == left_sum:
                return i

            left_sum += nums[i]

        return -1

solution = Solution()

print(solution.findMiddleIndex([2,3,-1,8,4]))
print(solution.findMiddleIndex([1,-1,4]))
print(solution.findMiddleIndex([2,5]))