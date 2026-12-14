class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        
        from collections import defaultdict

        hashMap = defaultdict(int)
        hashMap[s[:10]] = 1

        res = []
        for r in range(10, len(s)):
            subString = s[r-10+1:r+1]
            hashMap[subString] += 1
            if hashMap[subString] == 2:
                res.append(subString) 

        return res





