class Solution:
    def minMoves(self, nums: list[int]) -> int:
        n=len(nums)
        minimum=min(nums)
        sum=0
        for i in range(n):
            sum=sum+nums[i]
        return sum-(n*minimum)

            
        