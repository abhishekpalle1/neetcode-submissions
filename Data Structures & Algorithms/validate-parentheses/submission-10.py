class Solution:
    def isValid(self, s: str) -> bool:

        mapping = {')' : '(', '}' : '{' , ']' : '['}
        stack = []

        for c in s:
            if len(stack) > 0 and c in mapping:
                if mapping[c] == stack[-1]:
                    stack.pop(-1)
                else:
                    return False
            else:
                stack.append(c)

        return True if len(stack) == 0 else False