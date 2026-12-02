class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        l=[]
        n=len(nums)
        suffix=[1]
        preffix=[1]
        
        S=1
        for i in range(n-1):
        
           preffix.append(preffix[-1]*nums[i])
        for j in range(n-1,-1,-1):
            S*=nums[j]
            suffix.append(S)
        sufix=suffix[:-1]
        sufix.reverse()
        for k in range(n):
            l.append(preffix[k]*sufix[k])
    
        return l
