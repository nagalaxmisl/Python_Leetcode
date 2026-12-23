class Solution(object):
    def findEvenNumbers(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """

        result = set()

        for i in range(len(digits)):
            for j in range(len(digits)):
                for k in range(len(digits)):

                    if i == j or j == k or k == i:
                        continue

                    if digits[i] == 0:
                        continue

                    if digits[k] % 2 != 0:
                        continue

                    num = digits[i] * 100 + digits[j] * 10 + digits[k]

                    result.add(num)

        return sorted(result)

solution = Solution()

print(solution.findEvenNumbers([2,1,3,0]))
print(solution.findEvenNumbers([2,2,8,8,2]))
print(solution.findEvenNumbers([3,7,5]))