class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        pointer1 = m - 1
        pointer2 = n - 1
        r = m + n - 1

        while pointer2 >= 0:
            if pointer1 >=0 and nums2[pointer2] < nums1[pointer1]:
                nums1[r] = nums1[pointer1]
                pointer1 -=1
            else: 
                nums1[r] = nums2[pointer2]
                pointer2 -= 1
            
            r -= 1