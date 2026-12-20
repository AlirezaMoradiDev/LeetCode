class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        lst = []
        i = 0
        while i < len(nums):
            current_min = nums[i]
            current_max = nums[i]
            j = 1
            j += i
            while j < len(nums):
                current_min = min(current_min, nums[j])
                current_max = max(current_max, nums[j])
                answer = current_max - current_min
                if answer != 0: 
                    lst.append(answer)
                j += 1  
            i += 1
        return sum(lst)