class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        low=1
        high=max(piles)
        ans=high
        while low<=high:
            mid=low+(high-low)//2
            hour=0
            for pile in piles:
                hour+=(pile+mid-1)//mid
            if hour<=h:
                ans=mid
                high=mid-1
            else:
                low=mid+1
        return ans
            