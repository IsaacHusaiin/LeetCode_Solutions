class Solution:
    def isValid(self, s: str) -> bool:
        stack =[]
        pairs = {")": "(", "}": "{", "]": "["}

        for c in s :
            if c in "({[":
                stack.append(c)
            else:
                if not stack:
                    return False
                most_recent = stack.pop()

                if most_recent != pairs[c]:
                    return False
        return len(stack) == 0

