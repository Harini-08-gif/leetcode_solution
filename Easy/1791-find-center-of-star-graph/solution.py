class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        d={}

        l=[]
        for i in range(len(edges)):
            for j in range(len(edges[i])):
                l.append(edges[i][j])
        for h in l:
            d[h]=d.get(h,0)+1
        i=max(d.values())
        for k in d:
            if d[k]==i:
                return k
