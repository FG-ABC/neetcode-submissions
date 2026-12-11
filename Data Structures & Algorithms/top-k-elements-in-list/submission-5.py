class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        solution: list[int] = []
        pool: list[list[int]] = [ [] for _ in range(len(nums)+1)]
        freq_map = {}
        for num in nums:
            if num not in freq_map:
                freq_map[num] = 0
            freq_map[num] += 1

        for key in list(freq_map.keys()):
            (pool[freq_map[key]]).append(key)

        for i in range(1, len(nums) + 1):
            if len(solution) >= k:
                break
            solution += pool[-i]

        return solution