from functools import cmp_to_key as ctk

class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        nums=[str(i) for i in nums]
        
        def solve(a,b):
            if a+b>b+a:
                return -1
            elif a+b<b+a:
                return 1
            else:
                return 0

        nums.sort(key=ctk(solve))
        ans="".join(nums)
        return ans if ans[0]!='0' else '0'