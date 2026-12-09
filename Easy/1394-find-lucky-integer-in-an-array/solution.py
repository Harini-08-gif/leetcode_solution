class Solution:
    def findLucky(self, arr: list[int]) -> int:
        s=-1
        l=[]
        w=list(dict.fromkeys(arr))
        n=len(w)
        for i in range(n):

            if arr.count(w[i])==w[i]:
                l.append(w[i])
        if not l:
            return s
        return max(l)     
                
