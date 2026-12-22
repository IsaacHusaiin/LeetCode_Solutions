class Solution:
    def insert(self, intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
        result =[]
        ns = newInterval[0]
        ne = newInterval[1]
        inserted = False


        for s,e in intervals:
            if e < ns:
                result.append([s, e])
            elif s > ne:
                if not inserted:
                    result.append([ns, ne])
                    inserted = True
                result.append([s,e])
            else:
                ns =min(s,ns)
                ne = max(e,ne)
        if not inserted:
            result.append([ns, ne])
        return result
