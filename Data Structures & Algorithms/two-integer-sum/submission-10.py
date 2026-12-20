class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_dict = {}

        for i, n in enumerate(nums):
            diff = target - n
            if diff in num_dict and num_dict[diff] != i:
                return [num_dict[diff], i]
            
            num_dict[n] = i
        
        return [-1,-1]