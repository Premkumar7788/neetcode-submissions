class Solution:

    def encode(self, strs: List[str]) -> str:
        s=""
        for i in strs:
            if len(i)<10:
                s=s+"00"+str(len(i))+i
            elif 10<=len(i)<100:
                s=s+"0"+str(len(i))+i
            else:
                s=s+str(len(i))+i
        return s

    def decode(self, s: str) -> List[str]:
        a=[]
        b=0
        while(b<len(s)):
            l=int(s[b :b+3])
            sr=s[b+3: b+l+3]
            b=b+3+l
            a.append(sr)
        return a