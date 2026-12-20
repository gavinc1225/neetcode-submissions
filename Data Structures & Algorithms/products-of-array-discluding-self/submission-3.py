class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        '''
        recommended space and time: O(n)

        steps:
         1) create two arrays: prefix and suffix
         2) each value in these arrays is the product up to that num
         3) since you have prefix and suffix you now have the product of
            nums before and after num excluding the num.
         4) creating one more array that stores the product of prefix and suffix
            at each index will be your answer

        '''
        prefix = [0] * len(nums)
        prefix[0] = 1
        suffix = [0] * len(nums)
        suffix[len(nums)-1] = 1

        for i in range(1, len(nums)):
            prefix[i] = prefix[i-1] * nums[i-1]
        
        for i in range(len(nums)-2, -1, -1):
            suffix[i] = suffix[i+1] * nums[i+1]
        
        res = []

        for i in range(len(nums)):
            res.append(prefix[i] * suffix[i])

        return res
