class Solution(object):
    def getConcatenation(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """

        nums1 = nums
        nums2 = nums

        result = nums1 + nums2

        return result

solution = Solution()

print(solution.getConcatenation([1,2,1]))
print(solution.getConcatenation([1,3,2,1]))