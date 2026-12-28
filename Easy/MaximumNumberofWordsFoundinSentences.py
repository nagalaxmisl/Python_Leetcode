class Solution(object):
    def mostWordsFound(self, sentences):
        """
        :type sentences: List[str]
        :rtype: int
        """
        max_count = 0

        for sentence in sentences:
            words = sentence.split()
            count = len(words)
            max_count = max(count, max_count)

        return max_count

solution = Solution()

print(solution.mostWordsFound(["please wait", "continue to fight", "continue to win"]))
print(solution.mostWordsFound(["alice and bob love leetcode", "i think so too", "this is great thanks very much"]))
