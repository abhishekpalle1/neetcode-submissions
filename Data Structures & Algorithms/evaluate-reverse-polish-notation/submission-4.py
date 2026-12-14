class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        operator_set = set(['+', '-', '*', '/'])
        stack = []

        for token in tokens:

            if token not in operator_set:
                stack.append(int(token))

            elif token == "+":
                stack.append(stack.pop(-2) + stack.pop(-1))

            elif token == "*":
                stack.append(stack.pop(-2) * stack.pop(-1))

            elif token == "-":
                stack.append(stack.pop(-2) - stack.pop(-1))

            elif token == "/":
                stack.append(int(stack.pop(-2) / stack.pop(-1)))
                                
        return stack[0]
        