class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == '0' or num2 == '0':
            return '0'
        # normal school multiplication, digits stored in an array
        ans = [0] * (len(num1) + len(num2))
        for i in range(len(num1) - 1, -1, -1):
            for j in range(len(num2) - 1, -1, -1):
                a = ord(num1[i]) - ord('0')
                b = ord(num2[j]) - ord('0')
                cur = a * b + ans[i + j + 1]
                ans[i + j + 1] = cur % 10
                ans[i + j] += cur // 10
        if ans[0] == 0:
            ans = ans[1:]
        return ''.join(str(d) for d in ans)
