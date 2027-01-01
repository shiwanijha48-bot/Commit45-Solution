class Solution:
    def maxSubArray(self, nums):
        maxi = float('-inf')
        currsum = 0
        for i in range(len(nums)):
            currsum += nums[i]
            if currsum > maxi:
                maxi = currsum
            if currsum < 0:
                currsum = 0
        return maxi


'''
Kadane's Algorithm
Given an integer array nums, find the subarray with the largest sum and return the sum of the elements present in that subarray.

A subarray is a contiguous non-empty sequence of elements within an array.

Example 1:
Input: nums = [2, 3, 5, -2, 7, -4]

Output: 15

Explanation:

The subarray from index 0 to index 4 has the largest sum = 15

Example 2:
Input: nums = [-2, -3, -7, -2, -10, -4]

Output: -2

Explanation:

The element on index 0 or index 3 make up the largest sum when taken as a subarray

Example 3:
Input: nums = [-1, 2, 3, -1, 2, -6, 5]

Output:
6
Still unsure what the problem is asking ?

Let’s go through a few more examples, step by step, to make it clearer.

Constraints:
1 <= nums.length <= 105
-104 <= nums[i] <= 104
'''
