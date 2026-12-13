"""Reference implementations for selected Blind 75 array problems."""

def two_sum(nums: list[int], target: int) -> list[int]:
    """O(n) time, O(n) space."""
    seen = {}
    for index, value in enumerate(nums):
        if target - value in seen:
            return [seen[target - value], index]
        seen[value] = index
    return []

def max_profit(prices: list[int]) -> int:
    """O(n) time, O(1) space."""
    low = float("inf")
    best = 0
    for price in prices:
        low = min(low, price)
        best = max(best, price - low)
    return best

def contains_duplicate(nums: list[int]) -> bool:
    """O(n) time, O(n) space."""
    return len(set(nums)) != len(nums)

def product_except_self(nums: list[int]) -> list[int]:
    """O(n) time, O(1) auxiliary space excluding output."""
    output = [1] * len(nums)
    prefix = 1
    for i, value in enumerate(nums):
        output[i] = prefix
        prefix *= value
    suffix = 1
    for i in range(len(nums) - 1, -1, -1):
        output[i] *= suffix
        suffix *= nums[i]
    return output

def max_subarray(nums: list[int]) -> int:
    """O(n) time, O(1) space. Input must be nonempty."""
    if not nums:
        raise ValueError("expected a nonempty array")
    current = best = nums[0]
    for value in nums[1:]:
        current = max(value, current + value)
        best = max(best, current)
    return best
