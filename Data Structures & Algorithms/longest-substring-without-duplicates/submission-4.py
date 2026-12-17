class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:


        # "zxyzxyz"
        l = 0
        hashSet = set()
        maxLen = 0

        for r in range(len(s)):
            
            while s[r] in hashSet:
                hashSet.remove(s[l])
                l += 1 

            hashSet.add(s[r])
            maxLen = max(maxLen, r - l + 1)

        return maxLen

