class Solution(object):
    def truncateSentence(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: str
        """

        words = s.split()

        result = words[:k]

        return " ".join(result)

solution = Solution()

print(solution.truncateSentence("Hello how are you Contestant", 4))
print(solution.truncateSentence("What is the solution to this problem", 4))
print(solution.truncateSentence("chopper is not a tanuki", 4))