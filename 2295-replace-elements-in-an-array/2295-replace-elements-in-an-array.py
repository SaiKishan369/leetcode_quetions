
class Solution(object):
    def arrayChange(self, nums, operations):
        """
        :type nums: List[int]
        :type operations: List[List[int]]
        :rtype: List[int]
        """

        pos = {}

        # Store each number and its index
        for i in range(len(nums)):
            pos[nums[i]] = i

        # Process operations
        for old, new in operations:
            idx = pos[old]

            nums[idx] = new

            pos[new] = idx
            del pos[old]

        return nums
