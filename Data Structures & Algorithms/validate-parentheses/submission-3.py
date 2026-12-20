class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        bracket = {
            "(" : ")",
            "{" : "}",
            "[" : "]"   
        }

        for i in s:
            if i in bracket.keys():
                stack.append(i)
            
            if i in bracket.values() and len(stack) == 0:
                return False
            
            if i in bracket.values() and len(stack) > 0:
                to_check = stack[-1]

                if i != bracket[to_check]:
                    return False
                else:
                    stack.pop()
        
        if len(stack) != 0:
            return False
        return True