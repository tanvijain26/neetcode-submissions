class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res=[]
        def solve(path,nums):
            if not nums:
                res.append(path[:])
                return
            for i in range(len(nums)):
                path.append(nums[i])
                solve(path,nums[:i]+nums[i+1:])
                path.pop()
        solve([],nums)
        return res

