class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        temp = temperatures 
        size = len(temperatures)
                            #  0  1  2  3  4  5  6
                            # [30,38,30,36,35,40,28]
        result = [0] * size # [ 1, 0, 1, 2, 1, 0, 0]
        stack = []          # [ 1,  ]
        
        for i in range(size): # 5
            if i == 0:
                stack.append(i)
                continue

            while len(stack) > 0 and temp[stack[-1]] < temp[i]:
                result[stack[-1]] = i - stack[-1]
                stack.pop()

            stack.append(i)

        while len(stack) > 0:
            result[stack[-1]] = 0
            stack.pop()

        return result
                

            

            

