class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        #Instead of brute force, we take a number and find a min
        #If we don't have a min or max we make that our min
        #If the next number is less than it that becomes our minimum
        #Now if we have a min and the next number is greater we keep that "transaction" we can "add" it to our total
        #and we continue, now if the following number is greater than our max,
        #We don't add our transaction and we make that our new max
        min, max = None, None
        res = 0
        idx = 0
        while idx < len(prices):
            if min is None:
                min = prices[idx]
                idx += 1
                continue
            if max is None:
                if prices[idx] > min:
                    max = prices[idx]
                else:
                    min = prices[idx]
            else:
                if prices[idx] > max:
                    max = prices[idx]
                else:
                    res += max - min
                    min, max = prices[idx], None
            idx += 1
        if min is not None and max is not None:
            res += max - min
        return res