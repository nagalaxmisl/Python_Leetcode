class Solution(object):
    def isSumEqual(self, firstWord, secondWord, targetWord):
        """
        :type firstWord: str
        :type secondWord: str
        :type targetWord: str
        :rtype: bool
        """

        def getValue(word):

            value = ""

            for ch in word:
                digit = ord(ch) -ord('a')
                value += str(digit)

            return int(value)

        firstWord = getValue(firstWord)
        secondWord = getValue(secondWord)
        targetWord = getValue(targetWord)

        return firstWord + secondWord == targetWord

solution = Solution()

print(solution.isSumEqual(firstWord = "acb", secondWord = "cba", targetWord = "cdb"))
print(solution.isSumEqual(firstWord = "aaa", secondWord = "a", targetWord = "aab"))
print(solution.isSumEqual(firstWord = "aaa", secondWord = "a", targetWord = "aaaa"))