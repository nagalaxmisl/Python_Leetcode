class Solution(object):
    def smallestEqual(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        for i in range(len(nums)):
            if nums[i] == i % 10:
                return i

        return -1

solution = Solution()

print(solution.smallestEqual([0,1,2]))
print(solution.smallestEqual([4,3,2,1]))
print(solution.smallestEqual([1,2,3,4,5,6,7,8,9,0]))