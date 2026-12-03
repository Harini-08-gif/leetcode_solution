class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:
        d={}
        n=len(numbers)
        prefix=0
        for i in range(n):
            need=target-numbers[i]
            if need in d:
                return d[need]+1,i+1
            d[numbers[i]]=i
        
