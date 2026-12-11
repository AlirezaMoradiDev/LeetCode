class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        s1 = set(nums1)
        s2 = set(nums2)

        lst = list(s1.intersection(s2))
        
        answer = []
        d1 = {number: nums1.count(number) for number in lst}
        d2 = {number: nums2.count(number) for number in lst}

        d3 = dict(sorted(d1.items()))
        d4 = dict(sorted(d2.items()))

        x = 0
        while x < len(d3.items()):
            answer.extend([(list(d3.keys())[x])] * min(list(d3.values())[x], list(d4.values())[x]))
            x += 1

        return answer