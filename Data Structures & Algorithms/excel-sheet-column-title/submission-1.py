class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        if columnNumber < 27:
            return chr(ord('A')+columnNumber-1)
        ans = []
        while columnNumber > 0:
            columnNumber -= 1
            rem = columnNumber % 26
            ans.append(chr(ord('A')  +rem))
            columnNumber //= 26
        # print(ans)
        return "".join(ans[::-1])



        