class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """

        s =list(s)

        for i in range(1,len(s),2):
            shift = int(s[i])
            s[i] = chr(ord(s[i-1])+shift)

        return "".join(s)

solution = Solution()

print(solution.replaceDigits("a1c1e1"))
print(solution.replaceDigits("a1b2c3d4e"))
