import operator
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = {
            "+": operator.add,
            "-": operator.sub,
            "/": lambda a, b: int(a / b),
            "*": operator.mul
        }
        stack = []
        for token in tokens:
            if token not in operators:
                stack.append(int(token))
            else:
                valB = stack.pop()
                valA = stack.pop()
                op_func = operators.get(token)
                res = op_func(valA, valB)
                stack.append(res)
        return stack[0]