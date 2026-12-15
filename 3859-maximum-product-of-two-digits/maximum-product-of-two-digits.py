class Solution:
    def maxProduct(self, n: int) -> int:
        d=[]
        while n>0:
            d.append(n%10)
            n//=10
        d.sort(reverse=True)
        return d[0]*d[1]

        