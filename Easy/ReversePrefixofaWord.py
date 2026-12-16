class Solution(object):
    def reversePrefix(self, word, ch):
        """
        :type word: str
        :type ch: str
        :rtype: str
        """

        index = word.find(ch)

        if index == -1:
            return word

        prefix = word[:index+1]
        prefix = prefix[::-1]
        remaining = word[index+1:]

        return prefix + remaining

solution = Solution()

print(solution.reversePrefix(word = "abcdefd", ch = "d"))
print(solution.reversePrefix(word = "xyxzxe", ch = "z"))
print(solution.reversePrefix(word = "abcd", ch = "z"))