class Solution:
    def findErrorNums(self, nums: list[int]) -> list[int]:
        ans = []
        l = len(nums)
        seen = [False] * l


        for num in nums:
            idx = num - 1


            if seen[idx] == True:
                ans.append(num)
            

            seen[idx] = True
        

        for i in range(l):
            if seen[i] == False:
                ans.append(i + 1)
                break


        return ans
