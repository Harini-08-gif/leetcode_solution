class Solution:
    
    def numOfSubarrays(self, arr: list[int], k: int, threshold: int) -> int:
        n = len(arr)
        window = sum(arr[:k])
        target = threshold * k
        
        # Check the first window right away
        count = 1 if window >= target else 0
        
        for i in range(k, n):
            window = window - arr[i - k] + arr[i]
            if window >= target:
                count += 1
                
        return count
