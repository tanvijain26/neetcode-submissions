class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s)<len(t): return ""
        freqt={}
        for i in t:
            freqt[i]=freqt.get(i,0)+1
        l=0
        have=0
        need=len(freqt)
        w={}
        res=""
        minlen=float("inf")
        for r in range(len(s)):
            ch=s[r]
            w[ch]=w.get(ch,0)+1
            if ch in freqt and w[ch]==freqt[ch]:
                have+=1
            while have==need:
                if r-l+1<minlen:
                    minlen=r-l+1
                    res=s[l:r+1]
                leftchar=s[l]
                w[leftchar]-=1
                if leftchar in freqt and w[leftchar]<freqt[leftchar]:
                    have-=1
                l+=1
        return res

