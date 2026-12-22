class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        reps = [[] for i in range(len(nums) + 1)]
        res = []

        for num in nums:
            count[num] = count[num] + 1
        
        for val, key in count.items():
            reps[key].append(val)

        for index in range(len(reps) - 1, 0, -1):
            for num in reps[index]:
                res.append(num)

                if len(res) == k:
                    return res