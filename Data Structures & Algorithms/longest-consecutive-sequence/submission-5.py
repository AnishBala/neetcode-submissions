class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        best = 0
        length = 0

        s = set(nums)

        for x in s: # iterate through VALUES of set
            if x - 1 not in s: # check if beginning of sequence (which is does x + 1 exist) 
                length = 1 # established x as beginning of seq
                while x + length in s: # keep incrementing x++ until length is finalized and no more updates
                    length += 1

                best = max(best, length)
        

        return best







        