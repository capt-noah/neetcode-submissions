class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        sSet = set()
        maxLen, l = 0, 0

        for r in range(len(s)):

            while s[r] in sSet:
                sSet.remove(s[l])
                l += 1
            sSet.add(s[r])
            maxLen = max(maxLen, r - l + 1)

        return maxLen