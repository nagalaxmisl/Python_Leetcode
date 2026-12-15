class Solution(object):
    def numOfStrings(self, patterns, word):
        """
        :type patterns: List[str]
        :type word: str
        :rtype: int
        """

        count = 0

        for pattern in patterns:
            if pattern in word:
                count += 1

        return count

solution = Solution()

print(solution.numOfStrings(patterns = ["a","abc","bc","d"], word = "abc"))
print(solution.numOfStrings(patterns = ["a","b","c"], word = "aaaaabbbbb"))
print(solution.numOfStrings(patterns = ["a","a","a"], word = "ab"))