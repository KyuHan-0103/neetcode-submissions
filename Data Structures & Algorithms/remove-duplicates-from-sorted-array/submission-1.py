class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        placer = 0
        indexer = 1
        dupes = 0
        while indexer < len(nums):
            if nums[indexer] == nums[placer]:
                indexer += 1
                dupes += 1
                continue
            placer += 1
            nums[placer] = nums[indexer]
            indexer += 1

        return len(nums) - dupes