class Solution(object):
    def maxSubsequence(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """

        indexed_nums = list(enumerate(nums))

        largest = sorted(indexed_nums, key=lambda x: x[1], reverse=True)[:k]

        largest.sort(key=lambda x: x[0])

        return [num for i, num in largest]


solution = Solution()

print(solution.maxSubsequence(nums = [2,1,3,3], k = 2))
print(solution.maxSubsequence(nums = [-1,-2,3,4], k = 3))
print(solution.maxSubsequence(nums = [3,4,3,3], k = 2))