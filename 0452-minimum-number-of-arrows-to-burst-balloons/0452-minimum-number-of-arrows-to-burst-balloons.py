class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        points.sort(key=lambda x: x[1])
        arrow_count =0
        arrow_position = float('-inf')

        for start,end in points:
            if start > arrow_position:
                arrow_count+=1
                arrow_position = end
        return arrow_count

