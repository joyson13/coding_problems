class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)

        max_len = 0
        for ele in nums_set:
            if ele - 1 not in nums_set:
                length = 0
                while ele + length in nums_set:
                    length += 1
                    max_len = max(length, max_len)

        return max_len