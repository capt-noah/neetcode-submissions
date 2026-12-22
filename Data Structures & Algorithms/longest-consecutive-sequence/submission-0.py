class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numsSet = set(nums)
        longest = 0
        size = 0

        for num in nums:

            if (num - 1) not in numsSet:
                size = 0

                while ( num + size) in numsSet:
                    size += 1

                longest = max(size, longest)

        return longest