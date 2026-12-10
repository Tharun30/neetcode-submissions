class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = sorted(set(nums))
        res = 1
        curr = 1
        if len(s)==0:
            return 0
        for i in range(1,len(s)):
            if s[i] - s[i-1] == 1:
                curr +=1
            else :
                res= max(res,curr)
                curr = 1
        res= max(res,curr)
        return res