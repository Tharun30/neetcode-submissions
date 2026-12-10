class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d= {}
        o=[]
        for i in nums :
            d[i] = d.get(i, 0) + 1
        sorted_items = sorted(d.items(), key=lambda x:x[1], reverse=True)

        for i in range(0,k):
            o.append(sorted_items[i][0])
        return o