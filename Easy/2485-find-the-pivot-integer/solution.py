class Solution:
    def pivotInteger(self, n: int) -> int:
        left=0
        nums=[]
        for i in range(1,n+1):
            nums.append(i)
        total=sum(nums)
        for j in range(n):
            right=total-left-nums[j]
            if right==left:
                return nums[j]
            left+=nums[j]
        return -1
