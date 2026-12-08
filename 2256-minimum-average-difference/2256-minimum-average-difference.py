class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        left_sum=0
        right_sum=sum(nums)
        min_diff=float('inf')
        ans=0
        for i in range(n):
            left_sum+=nums[i]
            right_sum-=nums[i]
            left_avg=left_sum//(i+1)
            if i==n-1:
                right_avg=0
            else:
                right_avg=right_sum//(n-i-1)
            diff=abs(left_avg-right_avg)
            if diff<min_diff:
                min_diff=diff
                ans=i
        return ans