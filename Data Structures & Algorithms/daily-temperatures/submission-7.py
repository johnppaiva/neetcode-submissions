class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        output = [0] * len(temperatures)

        for i in range(len(temperatures)):
            while stack and stack[-1][-1] < temperatures[i]:
                stackInd, stackT = stack.pop()
                days = i - stackInd
                output[stackInd] = days
            stack.append((i,temperatures[i]))

        return output