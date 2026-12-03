class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        
        count=0
        n=len(nums)
        d={0:1}
        prefix=0
        for i in range(n):
            prefix+=nums[i]
            need=prefix-k
            count+=d.get(need,0)
            d[prefix]=d.get(prefix,0)+1
        return count
