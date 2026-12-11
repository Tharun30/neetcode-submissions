class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for i in tokens :
            if i not in "+-*/":
                stack.append(int(i))
            else: 
                right = stack.pop()
                left = stack.pop()
                if i == "+":
                    res = left + right
                elif i == "-":
                    res = left - right
                elif i == "*":
                    res = left * right
                else:
                    res = int(left / right)
                stack.append(res)
        return stack[-1]