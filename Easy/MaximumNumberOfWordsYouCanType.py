class Solution(object):
    def canBeTypedWords(self, text, brokenLetters):
        """
        :type text: str
        :type brokenLetters: str
        :rtype: int
        """

        words = text.split()
        broken = set(brokenLetters)
        count = 0

        for word in words:
            can_type = True

            for ch in word:
                if ch in broken:
                    can_type = False
                    break

            if can_type:
                count += 1

        return count

solution = Solution()

print(solution.canBeTypedWords(text = "hello world", brokenLetters = "ad"))
print(solution.canBeTypedWords(text = "leet code", brokenLetters = "lt"))
print(solution.canBeTypedWords(text = "leet code", brokenLetters = "e"))
