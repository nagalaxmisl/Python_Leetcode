class Solution(object):
    def sortSentence(self, s):
        """
        :type s: str
        :rtype: str
        """

        words = s.split()

        result = [""] * len(words)

        for word in words:
            index = int(word[-1]) - 1
            result[index] = word[:-1]

        return " ".join(result)

solution = Solution()

print(solution.sortSentence("is2 sentence4 This1 a3"))
print(solution.sortSentence("Myself2 Me1 I4 and3"))
