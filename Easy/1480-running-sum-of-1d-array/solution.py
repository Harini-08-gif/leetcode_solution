class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        prefix=[]
        s=0
        n=len(nums)
        for i in range(n):
            s+=nums[i]
            prefix.append(s)
        return prefix
