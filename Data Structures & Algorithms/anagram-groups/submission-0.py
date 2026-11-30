class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d={}
        for i in strs:
            temp=[0]*26
            for j in i:
                temp[ord(j)-97]+=1
            temp=tuple(temp)
            if temp in d:
                d[temp].append(i)
            else:
                d[temp]=[i]
        return list(d.values())
