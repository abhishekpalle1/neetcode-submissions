class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        
        from collections import defaultdict

        hashMap = defaultdict(int)
        hashMap[s[:10]] = 1

        res = []
        for r in range(10, len(s)):
            hashMap[s[r-10+1:r+1]] += 1
            if hashMap[s[r-10+1:r+1]] == 2:
                res.append(s[r-10+1:r+1]) 

        # res = []
        # for key, value in hashMap.items():
        #     if value > 1:
        #         res.append(key)

        return res





