class Solution(object):
    def areAlmostEqual(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """

        diff = []

        for i in range(len(s1)):
            if s1[i] != s2[i]:
                diff.append(i)

        if len(diff) == 0:
            return True

        if len(diff) == 2:
            i, j = diff

            return s1[i] == s2[j] and s1[j] == s2[i]

        return False

solution = Solution()

print(solution.areAlmostEqual(s1 = "bank", s2 = "kanb"))
print(solution.areAlmostEqual(s1 = "attack", s2 = "defend"))
print(solution.areAlmostEqual(s1 = "kelb", s2 = "kelb"))