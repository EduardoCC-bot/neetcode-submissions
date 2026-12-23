class Solution:
    def isValid(self, s: str) -> bool:
        closers = {
            ")" : "(",
            "]" : "[",
            "}" : "{"
        }
        stack = []
        for c in s:
            if c in closers:
                if stack and stack[-1] == closers[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        
        while stack:
            c = stack.pop()
            if c in closers and stack[-1] == closers[c]:
                continue
            else:
                return False
            
        return True
