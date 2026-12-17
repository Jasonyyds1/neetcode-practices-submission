class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []

        for i in tokens:
            stack.append(i)
            if stack[-1] in '-+/*':
                operation = stack.pop()
                arg2 = int(float(stack.pop()))
                arg1 = int(float(stack.pop()))

                if operation == '-':
                    stack.append(str(arg1 - arg2))
                elif operation == '/':
                    stack.append(str(arg1 / arg2))
                elif operation == '+':
                    stack.append(str(arg1 + arg2))
                else:
                    stack.append(str(arg1 * arg2))

        return int(float(stack.pop()))