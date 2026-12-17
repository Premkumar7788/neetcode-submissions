class Solution:
    def getConcatenation(self, nums: List[int]) -> List[int]:
        a=nums
        for i in range(len(nums)):
            a.append(nums[i])
        return a