class Solution:
    def findMissingElements(self, nums: List[int]) -> List[int]:
        mi=min(nums)
        mx=max(nums)
        l=[]
        for i in range(mi,mx+1):
            if i not in nums:
                l.append(i)
        return l
