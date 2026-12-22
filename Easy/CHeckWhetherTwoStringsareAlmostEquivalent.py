from collections import Counter

class Solution(object):
    def checkAlmostEquivalent(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: bool
        """

        count1 = Counter(word1)
        count2 = Counter(word2)

        for ch in "abcdefghijklmnopqrstuvwxyz":

            if abs(count1[ch] - count2[ch]) > 3:
                return False

        return True

solution = Solution()

print(solution.checkAlmostEquivalent("abcdeef", "abaaac"))
print(solution.checkAlmostEquivalent("cccddabba", "babababab"))
print(solution.checkAlmostEquivalent("aaaa", "bccb"))