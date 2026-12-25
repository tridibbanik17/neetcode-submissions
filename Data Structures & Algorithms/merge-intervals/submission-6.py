# class Solution:
#     def merge(self, intervals: List[List[int]]) -> List[List[int]]:
#         if len(intervals) == 1:
#             return intervals
#         intervals.sort()
#         res = []
#         for i in range(1, len(intervals)):
#             start_interval = intervals[i-1][0] 
#             if intervals[i-1][0] <= intervals[i][0] <= intervals[i-1][1]:
#                 new_list = [intervals[i][0],intervals[i][1],intervals[i-1][0],intervals[i-1][1]]
#                 res.append([min(new_list),max(new_list)])
#             else:
#                 if i == 1:
#                     res.append(intervals[i-1])
#                 res.append(intervals[i])
#         return res

class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda i: i[0])
        res = [intervals[0]]
        for start, end in intervals[1:]:
            if res[-1][1] >= start:
                res[-1][1] = max(res[-1][1], end)
            else:
                res.append([start, end])   
        return res             


