class Solution:
    def resultingString(self, s: str) -> str:
        def are_consecutive(c1: str, c2: str) -> bool:
            o1 = ord(c1) - ord('a')
            o2 = ord(c2) - ord('a')
            return abs(o1 - o2) == 1 or abs(o1 - o2) == 25
        stack = []
        for char in s:
            if stack and are_consecutive(stack[-1], char):
                stack.pop()
            else:
                stack.append(char)
        return "".join(stack)