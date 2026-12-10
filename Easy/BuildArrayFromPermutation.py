class Solution(object):
    def buildArray(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        ans = []

        for i in range(len(nums)):

            ans.append(nums[nums[i]])

        return ans

solution = Solution()

print(solution.buildArray([0,2,1,5,3,4]))
print(solution.buildArray([5,0,1,2,3,4]))
