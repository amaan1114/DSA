# Runtime: 56 ms
# Memory: 36.6 MB

class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        num_set = set(nums)

        count = 0

        for num in num_set:
            if num - 1 not in num_set:
                curr = num
                temp = 1

                while curr + 1 in num_set:
                    curr += 1
                    temp += 1

                count = max(count, temp)

        return count