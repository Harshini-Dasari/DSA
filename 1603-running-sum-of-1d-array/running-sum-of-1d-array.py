class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        sum=0
        arr=[]
        for i in range(len(nums)):
            sum+=nums[i]
            arr.append(sum)
        return arr
        