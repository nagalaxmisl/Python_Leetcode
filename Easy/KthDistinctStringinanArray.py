from collections import Counter
class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        count = Counter(arr)

        result = []

        for ch in arr:
            if count[ch] == 1:
                result.append(ch)

        if len(result) >= k:
            return result[k-1]

        return ""

solution = Solution()

print(solution.kthDistinct(arr = ["d","b","c","b","c","a"], k = 2))
print(solution.kthDistinct(arr = ["aaa","aa","a"], k = 1))
print(solution.kthDistinct(arr = ["a","b","a"], k = 3))
