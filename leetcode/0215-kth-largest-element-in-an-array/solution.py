# Runtime: 55 ms
# Memory: 31.1 MB

class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        nums.sort()
        return nums[-k]
    