class Solution:
    def simplifyPath(self, path: str) -> str:
        part = path.split("/")
        stack =[]

        for p in part:
            if p == "..":
                if stack:
                    stack.pop()
            elif p == "" or p ==".":
                continue 
            else:
                stack.append(p)
        return "/" + "/".join(stack)
        