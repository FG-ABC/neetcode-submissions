class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        solution = []
        seen = {}

        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in seen:
                solution.append(seen[complement])
                solution.append(i)
                break
            seen[nums[i]] = i
        return solution