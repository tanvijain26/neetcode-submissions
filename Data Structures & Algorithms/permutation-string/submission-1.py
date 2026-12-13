class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1)>len(s2): return False
        freq1={}
        for i in s1:
            freq1[i]=freq1.get(i,0)+1
        k=len(s1)
        for i in range(len(s2)-k+1):
            freq2={}
            for j in range(i,i+k):
                freq2[s2[j]]=freq2.get(s2[j],0)+1
            if freq1==freq2:return True
        return False