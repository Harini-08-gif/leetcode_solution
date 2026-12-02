class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        total=sum(nums)
        n=len(nums)
        left=0
        
        
        for i in range(n):
            right=total-left-nums[i]
            if left==right:
                return i
            left+=nums[i]
        return -1

        
