"""Day 19: Bracket matching and postfix evaluation."""
import operator

PAIRS = {")": "(", "]": "[", "}": "{"}
OPERATORS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
}


def is_balanced(text):
    """True if every bracket is closed in the right order."""
    stack = []
    for ch in text:
        if ch in PAIRS.values():
            stack.append(ch)
        elif ch in PAIRS:
            # closing bracket must match the most recent opening one
            if not stack or stack.pop() != PAIRS[ch]:
                return False
    return not stack


def evaluate_postfix(expression):
    """Evaluate a space separated postfix expression."""
    stack = []
    for token in expression.split():
        if token in OPERATORS:
            if len(stack) < 2:
                raise ValueError("not enough operands")
            right = stack.pop()       # popped first, so it is the right side
            left = stack.pop()
            stack.append(OPERATORS[token](left, right))
        else:
            stack.append(float(token))
    if len(stack) != 1:
        raise ValueError("malformed expression")
    return stack[0]


if __name__ == "__main__":
    for sample in ("{[()]}", "([)]", "(("):
        print(sample, is_balanced(sample))   # True, False, False
    print(evaluate_postfix("3 4 + 2 *"))     # 14.0
    print(evaluate_postfix("10 2 8 * + 3 -"))  # 23.0
    print(evaluate_postfix("8 2 /"))         # 4.0
