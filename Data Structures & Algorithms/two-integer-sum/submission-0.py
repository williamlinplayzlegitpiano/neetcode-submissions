class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        Array = []
        for i, val in enumerate(nums):
            Array.append([val, i])
        
        Array.sort()
        i = 0
        j = len(nums) - 1
        while i<j:
            curr_sum = Array[i][0] + Array[j][0]
            if curr_sum == target:
                return [min(Array[i][1], Array[j][1]),
                        max(Array[i][1], Array[j][1])]
            elif curr_sum < target:
                i += 1
            else:
                j -= 1
        return []