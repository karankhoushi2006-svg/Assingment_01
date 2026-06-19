class Solution:
    def maxSubarraySum(self, arr):
        current = 0
        maximun = max(arr)
        for i in range (len(arr)):
            current = max(arr[i],(current+arr[i]))
            maximun = max(maximun,current)
        return maximun

obj = Solution()
arr = [-2,-4]
print(obj.maxSubarraySum(arr))