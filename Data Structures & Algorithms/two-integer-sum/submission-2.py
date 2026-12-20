class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        Array = []
        for i, val in enumerate(nums):
            Array.append([val, i])

        Array.sort()
        l, r = 0, len(nums)-1
        while l < r:
            curr_val = Array[l][0] + Array[r][0]
            if curr_val == target:
                return [min(Array[l][1], Array[r][1]), max(Array[l][1], Array[r][1])]
            elif curr_val < target:
                l += 1
            else:
                r -= 1
        return []