class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sums = {}

        for i, val in enumerate(nums):
            if target - val in sums:
                return [sums[target - val], i]

            sums[val] = i