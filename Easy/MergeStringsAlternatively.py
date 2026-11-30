class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        :type word1: str
        :type word2: str
        :rtype: str
        """

        result = ""

        for i in range(min(len(word1), len(word2))):

            result += word1[i]
            result += word2[i]

        result += word1[i+1:] if len(word1) > len(word2) else ""
        result += word2[i + 1:] if len(word2) > len(word1) else ""

        return result

solution = Solution()

print(solution.mergeAlternately(word1 = "abc", word2 = "pqr"))
print(solution.mergeAlternately(word1 = "ab", word2 = "pqrs"))
print(solution.mergeAlternately(word1 = "abcd", word2 = "pq"))