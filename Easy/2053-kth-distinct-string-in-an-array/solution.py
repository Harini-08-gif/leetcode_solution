class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        d={}
        for i in arr:
            d[i]=d.get(i,0)+1
        l=[]
        for j in d:
            if d[j]==1:
                l.append(j)
        if len(l)<k:
            return ""
        return l[k-1]
