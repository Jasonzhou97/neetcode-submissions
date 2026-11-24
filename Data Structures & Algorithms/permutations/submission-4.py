
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        numSet = set(nums)
        res = [[]]
        for n in numSet:
            ls = []
            for lst in res:
                for i in range(len(lst)+1):
                    lst_copy = lst.copy()
                    lst_copy.insert(i,n)
                    ls.append(lst_copy)
            res = ls
        return ls

                

