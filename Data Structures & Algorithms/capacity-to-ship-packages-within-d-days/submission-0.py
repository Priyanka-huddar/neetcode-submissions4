class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        left=max(weights)
        right=sum(weights)
        ans=right
        while left<=right:
            mid=(left+right)//2

            day_needs=1
            current_load=0

            for weight in weights:
                if current_load+weight>mid:
                    day_needs+=1
                    current_load=0
                current_load+=weight
            if day_needs<=days:
                ans=mid
                right=mid-1
            else:
                left=mid+1
        return ans
        