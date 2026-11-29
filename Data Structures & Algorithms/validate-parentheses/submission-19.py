class Solution:
    def isValid(self, s: str) -> bool:
        closeToOpen = {"]" : "[", "}": "{", ")" : "("}
        stack = []
        for p in s:
            if stack and p in closeToOpen:
                if closeToOpen[p] != stack[-1]:
                    return False
                stack.pop()
            else:
                stack.append(p)
        return len(stack) == 0