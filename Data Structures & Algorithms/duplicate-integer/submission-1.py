class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashMap = {}

        for i, val in enumerate(nums):
            if val in hashMap:
                return True

            hashMap[val] = i

        return False