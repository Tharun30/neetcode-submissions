class Solution:
    def isValid(self, s: str) -> bool:
        temp= []
        if len(s) <2 :
            return False
        for i in s:
            if i in "([{":
                temp.append(i)
            elif i == "}" and len(temp)>0:
                out = temp.pop()
                if out != "{":return False
            elif i == "]" and len(temp)>0:
                out = temp.pop()
                if out != "[": return False
            elif i == ")" and len(temp)>0:
                out = temp.pop()
                if out != "(": return False
            else : return False
        if len(temp) != 0: return False
        return True