class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        l = 0
        hashSet = set()
        maxSubstring = 0

        for r in range(len(s)):

            while s[r] in hashSet:
                hashSet.remove(s[l])
                l+=1
            
            hashSet.add(s[r])
            maxSubstring = max(maxSubstring, r - l + 1) 

        return maxSubstring





