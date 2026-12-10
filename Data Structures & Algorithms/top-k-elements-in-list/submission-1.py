class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        freq = [[] for i in range(len(nums)+1)]

        for i in nums:
            count[i] = 1+count.get(i,0)
        
        for key,co in count.items():
            freq[co].append(key)
        
        result = []

        for j in range(len(freq)-1,0,-1):
            for res in freq[j] :
                result.append(res)
                if len(result) == k:
                    return result
        
