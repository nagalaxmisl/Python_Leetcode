class Solution(object):
    def canBeIncreasing(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """

        count = 0

        for i in range(1, len(nums)):
            if nums[i] <= nums[i - 1]:
                count += 1

                if count > 1:
                    return False

                if i == 1 or nums[i] > nums[i - 2]:
                    nums[i - 1] = nums[i]

                else:
                    nums[i] = nums[i - 1]

        return True

solution = Solution()

print(solution.canBeIncreasing([1,2,10,5,7]))
print(solution.canBeIncreasing([2,3,1,2]))
print(solution.canBeIncreasing([1,1,1]))