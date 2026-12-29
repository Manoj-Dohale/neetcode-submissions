class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        n = len(nums)
        dict1 = {}
        for i in range(n):
            
            diff = target - nums[i]
            # print(diff)
            if nums[i] in dict1:
                return [dict1[nums[i]],i]
            else:
                dict1[diff] = i
        # print(dict1)
        return [-1,-1]

        