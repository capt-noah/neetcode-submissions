class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        size = len(nums)
        pref = [nums[0]] * size
        postf = [nums[size - 1]] * size


        for i in range(1, size - 1):
            pref[i] = nums[i] * pref[i - 1]


        for i in range(size - 2, 0, -1):
            postf[i] = nums[i] * postf[i + 1]

        


        for i in range(0, size):
            if i == 0:
                res.append(postf[i + 1])
                continue
            if i == len(nums) - 1:
                res.append(pref[i - 1])
                continue

            res.append(pref[i - 1] * postf[i + 1])

        return res




        



