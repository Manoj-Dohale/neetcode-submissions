class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        i = 0
        j = len(nums)-1
        if not nums :
            return i
        if j <= 0 and nums[i] == val: 
            nums.pop()
            return 0
        elif j < 0 and nums[i] != val: 
            return 1 
        while i <= j:
            while(i <= j and nums[i] != val):
                i+=1
            while i <= j and nums[j] == val:
                j -= 1
            if i < j:
                nums[i],nums[j] = nums[j],nums[i]
        # print(nums)
        return i