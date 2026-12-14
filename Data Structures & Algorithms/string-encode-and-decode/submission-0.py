class Solution:

    def encode(self, strs: List[str]) -> str:
        
        out = ""
        for s in strs:
            l = len(s)
            out += str(l) + "#" + s
        return out 

    def decode(self, s: str) -> List[str]:

        i = 0
        number = ""
        out = []

        while i < len(s):
            if s[i] in "0123456789":
                number += s[i]
                i += 1
            elif s[i] == "#":
                out_s = ""
                for j in range(i+1, i+1+int(number), 1):
                    out_s += s[j]                     
                i = i+1+int(number)
                number = ""
                out.append(out_s)

        return out 