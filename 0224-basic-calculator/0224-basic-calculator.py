class Solution:
    def calculate(self, s: str) -> int:
        stack = []
        result= 0
        sign = 1
        num =0 
        for char in s:
            if char.isdigit():
                num = num * 10 + int(char)
            elif char == "+" or char == "-":
                result +=sign * num
                num = 0
                sign = 1 if char == "+" else -1
            elif char == "(":
                stack.append(result)
                stack.append(sign)
                result =0
                sign =1
            elif char ==")":
                result += sign * num
                num = 0
                saved_sign = stack.pop()
                saved_result = stack.pop()
                result = saved_result + saved_sign * result
                sign = 1
        result += sign * num 
        return result

