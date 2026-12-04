class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        n=len(nums)
        window=sum(nums[:k])
        maximum=window
        for i in range(k,n):
            window=window-nums[i-k]+nums[i]
            maximum=max(window,maximum)
        return maximum/k
