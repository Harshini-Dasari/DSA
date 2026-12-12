class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        arr=[]
        maximum=max(candies)
        for i in range(len(candies)):
            sum=0
            sum+=candies[i]+extraCandies
            if sum>=maximum:
                arr.append(True)
            else:
                arr.append(False)
        return arr

            
        