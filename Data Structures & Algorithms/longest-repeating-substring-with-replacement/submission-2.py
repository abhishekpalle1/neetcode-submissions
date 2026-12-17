class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        from collections import defaultdict
        
        l = 0
        windowCount = defaultdict(int)
        maxLen = 0

        for r in range(len(s)):
            windowCount[s[r]] += 1
            while (r - l + 1) - max(windowCount.values()) > k:
                windowCount[s[l]] -= 1
                l += 1
            maxLen = max(maxLen, r - l + 1)
                
        return maxLen



