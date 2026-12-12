class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        num_length = len(nums)
        output = []
        prefix_products = {} # index : prefix product
        for i in range(num_length):
            if (i == 0):
                prefix_products[i] = 1
                continue
            prefix_products[i] = nums[i-1] * prefix_products[i-1]

        suffix_products = {}
        for i in range(1, num_length + 1):
            if (i == 1):
                suffix_products[num_length-i] = 1
                continue
            suffix_products[num_length-i] = nums[num_length+1-i] * suffix_products[num_length+1-i]

        for i in range(num_length):
            output.append(prefix_products[i] * suffix_products[i])

        return output