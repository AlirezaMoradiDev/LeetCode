class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        sort_dic = {}

        for char in s:
            if char not in sort_dic:
                sort_dic[char] = s.count(char)
        
        list_sort = sorted(list(sort_dic.values()))

        if len(sort_dic) <= k:
            return 0
        else:
            return sum(list_sort[:len(sort_dic) - k])
                