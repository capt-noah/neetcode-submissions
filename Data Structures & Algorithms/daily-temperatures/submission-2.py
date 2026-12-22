class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        temp = temperatures
        size = len(temp)
        res = [0] * size
        stack = []

        for i, t in enumerate(temp):

            while stack and temp[stack[-1]] < t:
                res[stack[-1]] = i - stack[-1]
                stack.pop()

            stack.append(i)

        return res