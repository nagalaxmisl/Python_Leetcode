class Solution(object):
    def areOccurrencesEqual(self, s):
        """
        :type s: str
        :rtype: bool
        """

        from collections import Counter

        count =  Counter(s)

        return len(set(count.values())) == 1

solution = Solution()

print(solution.areOccurrencesEqual("abacbc"))
print(solution.areOccurrencesEqual("aaabb"))
