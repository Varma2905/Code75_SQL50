class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        res = ""
        num = 0

        for ch in s:
            if ch.isdigit():
                num = num * 10 + int(ch)

            elif ch == '[':
                stack.append((res, num))
                num = 0
                res = ""

            elif ch == ']':
                pre, k = stack.pop()
                res = pre + res * k

            else:
                res += ch

        return res