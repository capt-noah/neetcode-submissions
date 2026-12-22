class Solution:
    def isValid(self, s: str) -> bool:
        hashMap = {'{': '}', '(': ')', '[': ']'}
        stack = []

        for char in s:
            if char in hashMap:
                stack.append(char)

            elif stack and char == hashMap[stack[-1]]:
                stack.pop()

            else:
                return False

        return len(stack) == 0