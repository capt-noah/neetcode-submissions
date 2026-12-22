class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []

        def getProd(nums: List[int]) -> List[int]:
            prodList = []
            for i, num in enumerate(nums):
                if i == 0:
                    prodList.append(1 * num)
                    continue
                prodList.append(num * prodList[i - 1]) 
            return prodList

        pref = getProd(nums)
        postf = getProd(nums[::-1])[::-1]

        for i, num in enumerate(nums):
            if i == 0:
                res.append(postf[i + 1])
                continue
            if i == len(nums) - 1:
                res.append(pref[i - 1])
                continue

            res.append(pref[i - 1] * postf[i + 1])

        return res




        



