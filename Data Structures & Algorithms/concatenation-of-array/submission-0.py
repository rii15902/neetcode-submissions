class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        #return nums+nums   --easiest way to do but need to know what is happening in backend
        #OR
        #return nums*2
        #OR
        '''ans = list(nums)
        for i in nums:
            ans.append(i)
        return ans'''
        #OR
        ans = []
        for _ in range(2):        # Here _ means "I don't care about this variable; I just need to  repeat something.". You can also use i.
            for num in nums:
                ans.append(num)
        return ans

        