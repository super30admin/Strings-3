class Solution:
    def calculate(self, s: str) -> int:

        stack = []
        num = 0
        operator = '+'

        # Add a space at the end so the last number also gets processed.
        s += ' '

        for char in s:

            # Build the number because it may contain multiple digits.
            if char.isdigit():
                num = num * 10 + int(char)

            # Process the number whenever we reach an operator or a space at the end.
            if char in '+-*/ ':

                if operator == '+':
                    stack.append(num)

                elif operator == '-':
                    stack.append(-num)

                elif operator == '*':
                    stack.append(stack.pop() * num)

                elif operator == '/':
                    # int() truncates the result toward zero.
                    stack.append(int(stack.pop() / num))

                # Save the current operator for the next number.
                if char != ' ':
                    operator = char

                num = 0

        # Addition and subtraction are handled by adding signed values.
        return sum(stack)


# Time Complexity: O(n), because we traverse the expression once
# and each stack operation takes O(1) time.
#
# Space Complexity: O(n), because the stack can store up to
# one value for each number in the expression.