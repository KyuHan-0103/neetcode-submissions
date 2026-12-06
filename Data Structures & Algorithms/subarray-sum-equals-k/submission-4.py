class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        #With every step, we add the difference of k - total to the list or increase its corresponding count by one. 
        #Then we check if the current number we are at exists in the dict,
        #If so we add its count to res
        map = {0 : 1}
        res = 0
        total = 0
        for num in nums:
            total += num
            res += map.get(total - k, 0)
            map[total] = map.get(total, 0) + 1
        return res

