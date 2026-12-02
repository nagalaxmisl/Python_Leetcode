import re


class Solution(object):
    def numDifferentIntegers(self, word):
        """
        :type word: str
        :rtype: int
        """

        word = re.sub(r'[a-z]', ' ', word)

        numbers = word.split()

        unique = set()

        for num in numbers:
            num = num.lstrip('0')

            if num == "":
                num = '0'

            unique.add(num)

        return len(unique)

solution = Solution()

print(solution.numDifferentIntegers("a123bc34d8ef34"))
print(solution.numDifferentIntegers("leet1234code234"))
print(solution.numDifferentIntegers("a1b01c001"))


