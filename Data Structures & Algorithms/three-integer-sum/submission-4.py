class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        size = len(nums) - 1

        # [ -4, -1, -1, 0, 1, 2 ]
        #            l        r

        for i, num in enumerate(nums):

            if i > 0 and num == nums[i - 1]:
                continue

            l ,r = i + 1, size

            while l < r:

                threeSum = num + nums[l] + nums[r]

                if threeSum > 0:
                    r -= 1
                
                elif threeSum < 0:
                    l += 1

                else:
                    res.append([num, nums[l], nums[r]]) # [-3, -2, -2]
                    l += 1

                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
        return res


