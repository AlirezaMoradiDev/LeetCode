class Solution:
    def sumOfTheDigitsOfHarshadNumber(self, x: int) -> int:
        s = sum(list(map(int, list(str(x)))))
        return s if x % s == 0 else -1
        