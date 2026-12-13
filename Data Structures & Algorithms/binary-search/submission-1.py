class Solution:
    def search(self, nums: List[int], target: int) -> int:
        first , last , mid = 0,len(nums)-1,len(nums)//2

        while first<=last:
            if nums[mid] == target:
                return mid 
            elif target > nums[mid]:
                first = mid+1
            else:
                last = mid -1 
            mid = (last + first) //2
        return -1