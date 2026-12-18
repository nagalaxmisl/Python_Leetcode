class Solution(object):
    def areNumbersAscending(self, s):
        """
        :type s: str
        :rtype: bool
        """

        words = s.split()

        previous = -1

        for word in words:
            if word.isdigit():
                current = int(word)

                if current <= previous:
                    return False

                previous = current

        return True

solution = Solution()

print(solution.areNumbersAscending("1 box has 3 blue 4 red 6 green and 12 yellow marbles"))
print(solution.areNumbersAscending("hello world 5 x 5"))
print(solution.areNumbersAscending("sunset is at 7 51 pm overnight lows will be in the low 50 and 60 s"))