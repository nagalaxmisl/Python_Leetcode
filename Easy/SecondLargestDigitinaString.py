class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """

        second = -1
        largest = -1

        for ch in s:
            if ch.isdigit():
                digit = int(ch)

                if digit > largest:
                    second = largest
                    largest = digit

                elif digit < largest and digit > second:
                    second = digit

        return second

solution = Solution()

print(solution.secondHighest("dfa12321afd"))
print(solution.secondHighest("abc1111"))