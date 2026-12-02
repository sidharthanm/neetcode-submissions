class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        res = [] 
        def rec(cur,i):
            if i==len(nums):
                tmp = cur.copy()
                tmp.sort()
                tmp = tuple(tmp)
                res.append(tmp)
                return
            rec(cur,i+1)
            cur.append(nums[i])
            rec(cur,i+1)
            cur.pop()

        rec([],0)

        return list(set(res))


