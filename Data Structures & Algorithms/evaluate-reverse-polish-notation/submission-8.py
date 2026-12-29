import operator

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        operators = {
            '+' : operator.add,
            '-' : operator.sub,
            '*' : operator.mul,
            '/' : lambda a, b : int(a / b)  
        }

        stack = []

        for t in tokens:
            if t in operators:
                b = stack.pop()
                a = stack.pop()

                ans = operators[t](a, b)
                stack.append(ans)

            else:
                stack.append(int(t))

        return stack[0]

        