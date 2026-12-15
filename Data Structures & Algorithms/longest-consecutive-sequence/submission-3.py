class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # build set
        # loop over set, check if start of sequence, count up with x+1, x+2, etc
        length = 0
        best = 0
        s = set(nums)
        for i in s:
            if i - 1 not in s:
                length = 1
                while i + length in s:
                    length += 1
            best = max(best, length)
        
        return best



        