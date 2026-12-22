from collections import Counter

class Solution(object):
    def countWords(self, words1, words2):
        """
        :type words1: List[str]
        :type words2: List[str]
        :rtype: int
        """

        count1 = Counter(words1)
        count2 = Counter(words2)

        count = 0

        for word in count1:

            if count1[word] == 1 and count2[word] == 1:
                count += 1

        return count

solution = Solution()

print(solution.countWords(words1 = ["leetcode","is","amazing","as","is"], words2 = ["amazing","leetcode","is"]))
print(solution.countWords(words1 = ["b","bb","bbb"], words2 = ["a","aa","aaa"]))
print(solution.countWords(words1 = ["a","ab"], words2 = ["a","a","a","ab"]))
