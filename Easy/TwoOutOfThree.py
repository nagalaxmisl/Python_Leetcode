class Solution(object):
    def twoOutOfThree(self, nums1, nums2, nums3):
        set1 = set(nums1)
        set2 = set(nums2)
        set3 = set(nums3)

        result = (set1 & set2) | (set1 & set3) | (set2 & set3)

        return list(result)

solution = Solution()

print(solution.twoOutOfThree(nums1 = [1,1,3,2], nums2 = [2,3], nums3 = [3]))
print(solution.twoOutOfThree(nums1 = [3,1], nums2 = [2,3], nums3 = [1,2]))
print(solution.twoOutOfThree(nums1 = [1,2,2], nums2 = [4,3,3], nums3 = [5]))
