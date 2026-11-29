class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(List) - 1
        while left <= right:
            mid = (left + right) // 2
            if List[mid] == target:
                return mid
            if List[mid] < target:
                left = left - 1
            else:
                right = right + 1
        return -1

