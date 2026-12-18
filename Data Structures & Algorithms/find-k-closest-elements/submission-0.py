class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:

        minSum = float('inf')
        closestSum = 0
        l1 = 0
        r1 = 0
        
        l = 0

        for r in range(len(arr)):

            closestSum += abs(arr[r] - x)
                
            while r - l + 1 > k:

                if minSum > closestSum - abs(arr[r] - x):
                    minSum = closestSum - abs(arr[r] - x)
                    l1 = l
                    r1 = r - 1

                closestSum -= abs(arr[l] - x)
                l += 1
        
        if minSum > closestSum:
            l1 = l
            r1 = len(arr) - 1
        
        return arr[l1:r1+1]

                





                