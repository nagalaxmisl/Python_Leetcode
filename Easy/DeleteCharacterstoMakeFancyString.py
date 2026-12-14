class Solution(object):
    def makeFancyString(self, s):
        """
        :type s: str
        :rtype: str
        """

        result = []

        for ch in s:

            if len(result) >= 2 and result[-1] == ch and result[-2] == ch:
                continue

            result.append(ch)

        return "".join(result)

solution = Solution()

print(solution.makeFancyString("leeetcode"))
print(solution.makeFancyString("aaabaaaa"))
print(solution.makeFancyString("aab"))