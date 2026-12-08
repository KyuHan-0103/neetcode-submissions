class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l, r = 0, 0
        distance = 0
        while r < k:
            distance += abs(x - arr[r]) 
            r += 1
        min = distance
        res = arr[l:r]
        while r < len(arr):
            distance -= abs(x - arr[l])
            distance += abs(x - arr[r])
            l += 1
            r += 1
            if distance < min:
                min = distance
                res = arr[l:r]
            
        return res