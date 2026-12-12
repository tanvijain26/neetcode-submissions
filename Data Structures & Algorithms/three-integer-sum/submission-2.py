class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans=[]
        for i in range(len(nums)):
            seen=set()
            for j in range(i+1,len(nums)):
                if i!=j:
                    k=-(nums[i]+nums[j])
                    if k in seen:
                        ans.append([nums[i],nums[j],k])
                    seen.add(nums[j])
                    
        return list(set(tuple(sorted(x)) for x in ans))