class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        operatorsSet = set(['+', '-', '*', '/'])
        stack = []

        for token in tokens:
            if token not in operatorsSet:
                stack.append(int(token))
            else:
                a = stack.pop(-2)
                b = stack.pop(-1)
                if token == '+':
                    stack.append(a + b)
                elif token == '-':
                    stack.append(a - b)
                elif token == '*':
                    stack.append(a * b)
                elif token == '/':
                    stack.append(int(a / b))

        return stack[0]