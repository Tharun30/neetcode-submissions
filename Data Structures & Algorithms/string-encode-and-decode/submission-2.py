class Solution:

    def encode(self, strs: List[str]) -> str:
        s=""
        for i in strs:
            s+=str(len(i))+'#'+i
        return s
    def decode(self, s: str) -> List[str]:
        res=[]
        i = 0
        while i < len(s):
            sep = s.find("#",i)
            length = int(s[i:sep])
            string = s[sep+1 : sep+1+length]
            res.append(string)
            i=sep+1+length
        return res