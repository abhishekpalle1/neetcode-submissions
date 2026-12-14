class Solution:
    def isValid(self, s: str) -> bool:

        # "([{}])"
        # "["
        # "]"
        # closeToOpen = { ")" : "(", "]" : "[", "}" : "{" }
        # stack = []   

        # for c in s:
        #     if len(stack) > 0 and c in closeToOpen:
        #         if closeToOpen[c] == stack[-1]:
        #             stack.pop()
        #         else:
        #             return False
        #     else:
        #         stack.append(c)

        # return True if len(stack) == 0 else False

        stack = []
        closeToOpen = { ")" : "(", "]" : "[", "}" : "{" }

        for c in s:
            if c in closeToOpen:
                if stack and stack[-1] == closeToOpen[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)

        return True if not stack else False