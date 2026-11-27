class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        i = 0
        for c in s:
            if (c=="(" ) or (c=="{") or (c=="["):
                stack.append(c)
            else:
                if (len(stack)==0):
                    return False

                opener = stack.pop()
                if (isMatching(opener,c)==False):
                    return False
                
        
        if (len(stack)==0):
            return True
        return False
         


def isMatching(s1: str, s2: str) -> bool:
        
        if (s1=="("):
            return (s2==")")
        elif (s1=="{"):
            return (s2=="}")
        elif (s1=="["):
            return (s2=="]")
        else:
            return False

       