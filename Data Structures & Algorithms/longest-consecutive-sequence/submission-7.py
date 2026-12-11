class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0
        x=sorted(set(nums))
        maxi=1
        great=1
        for i in range(len(x)-1):
            if x[i]==x[i+1]-1:
                great+=1
            else:
                great=1
            maxi=max(maxi,great)
        return maxi

        