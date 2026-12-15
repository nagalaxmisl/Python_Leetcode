class Solution(object):
    def findGCD(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """

        smallest = min(nums)
        largest = max(nums)

        for i in range(smallest, 0, -1):
            if smallest % i == 0 and largest % i == 0:
                return i

solution = Solution()

print(solution.findGCD([2,5,6,9,10]))
print(solution.findGCD([7,5,6,8,3]))
print(solution.findGCD([3,3]))