class Solution(object):
    def countVowelSubstrings(self, word):
        """
        :type word: str
        :rtype: int
        """

        vowels = set("aeiou")
        count = 0

        for i in range(len(word)):
            found = set()

            for j in range(i, len(word)):
                if word[j] not in vowels:
                    break

                found.add(word[j])

                if len(found) == 5:
                    count += 1

        return count

solution = Solution()

print(solution.countVowelSubstrings("aeiouu"))
print(solution.countVowelSubstrings("unicornarihan"))
print(solution.countVowelSubstrings("cuaieuouac"))