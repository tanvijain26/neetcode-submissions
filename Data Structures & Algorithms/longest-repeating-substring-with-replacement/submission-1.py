class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l=0
        maxfreq=0
        ans=0
        cnt={}
        for r in range(len(s)):
            cnt[s[r]]=cnt.get(s[r],0)+1
            maxfreq=max(maxfreq,cnt[s[r]])
            if (r-l+1)-maxfreq>k:
                cnt[s[l]]-=1
                l+=1
            ans=max(ans,r-l+1)
        return ans
        