class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        s = set()

        for num in bulbs:
            if num not in s:
                s.add(num)
            else:
                s.remove(num)

        return sorted(list(s))