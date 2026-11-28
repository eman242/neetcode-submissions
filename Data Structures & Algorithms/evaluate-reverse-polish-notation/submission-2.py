class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack=[]
        for i in range(len(tokens)):
            elem=tokens[i]
            if (elem=="+") or (elem=="-") or (elem=="*") or (elem=="/"):
                n2 = stack.pop()
                n1 = stack.pop()
                op=elem
                answer = performOperation(op,n1,n2)
                stack.append(answer)
            else:
                stack.append(int(elem))
          
        final=stack.pop()
        return final


def performOperation(op:str,n1: int, n2: int) -> int:
    if (op=="+"):
        return n1 + n2
    elif (op=="-"):
        return n1 - n2
    elif (op=="*"):
        return n1 * n2
    else:# div
        return int(n1 / n2)




        