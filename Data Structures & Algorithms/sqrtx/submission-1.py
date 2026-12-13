class Solution:
    def mySqrt(self, x: int) -> int:
        left=0
        right=x
        res=0
        while left<=right:
            m=left+(right-left)//2

            if m*m<x:
                left=m+1
                res=m
            elif m*m>x:
                right=m-1
            else:
                return m
        return res      
                
                