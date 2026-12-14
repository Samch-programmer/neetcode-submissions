class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #read the length of array
        n=len(nums)
        
        #check the sum of pair elements
        for i in range(n):
            for j in range(i+1,n):

                if nums[i]+nums[j] == target:
                    return[i,j]
        #traverse the array forward if target is not got
        #return index of elements 
        
        