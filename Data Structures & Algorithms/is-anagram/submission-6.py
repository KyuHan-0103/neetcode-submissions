class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        counts_dict = {}
        if len(s) != len(t):
            return False
        for i in range(len(s)):
            counts_dict[s[i]] = counts_dict.get(s[i], 0) + 1
            counts_dict[t[i]] = counts_dict.get(t[i], 0) - 1
        
        for _, v in counts_dict.items():
            if v != 0:
                return False

        return True
        