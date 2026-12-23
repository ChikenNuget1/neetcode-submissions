class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for i in tokens:
            if i == "+":
                x1 = stack.pop()
                x2 = stack.pop()
                stack.append(x2 + x1)
            elif i == "-":
                x1 = stack.pop()
                x2 = stack.pop()
                stack.append(x2 - x1)
            elif i == "*":
                x1 = stack.pop()
                x2 = stack.pop()
                stack.append(x2 * x1)
            elif i == "/":
                x1 = stack.pop()
                x2 = stack.pop()
                stack.append(int(x2 / x1))
            else:
                stack.append(int(i))
        return int(stack[-1])