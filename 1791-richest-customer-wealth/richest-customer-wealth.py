class Solution:
    def maximumWealth(self, accounts: list[list[int]]) -> int:
        maximum=0
        for i in range(len(accounts)):
            sum=0
            for j in range(len(accounts[i])):
                sum+=accounts[i][j]
            maximum=max(maximum,sum)
        return maximum

            


        