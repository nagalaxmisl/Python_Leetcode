


class Solution(object):
    def targetIndices(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """

        result = []

        nums.sort()

        for i in range(len(nums)):
            if nums[i] == target:
                result.append(i)

        return result

solution = Solution()

print(solution.targetIndices(nums = [1,2,5,2,3], target = 2))
print(solution.targetIndices(nums = [1,2,5,2,3], target = 3))
print(solution.targetIndices(nums = [1,2,5,2,3], target = 5))