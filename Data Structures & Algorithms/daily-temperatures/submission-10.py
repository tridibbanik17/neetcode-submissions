# class Solution:
#     def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
#         out = []
#         for i in range(len(temperatures)):
#             for j in range(i+1,len(temperatures)):
#                 if j == len(temperatures) - 1 and temperatures[j] <= temperatures[i]:
#                     out.append(0)
#                     break
#                 elif temperatures[j] > temperatures[i]:
#                     out.append(j-i)
#                     break
#         out.append(0)
#         return out 


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        s = [] # [index, temp]
        res = [0] * len(temperatures)

        for i, t in enumerate(temperatures):
            while s and s[-1][1] < t:
                index, temp = s.pop()
                res[index] = i - index
            s.append([i,t])
        return res
