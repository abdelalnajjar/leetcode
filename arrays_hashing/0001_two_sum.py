# 1. Two Sum (Easy)
# Pattern: hash map | Time: O(n) | Space: O(n)

def sol(nums, target):
    """Return the indices of the two numbers that add up to target."""
    diff = {}  # partner each number needs -> its index
    for i in range(len(nums)):
        diff[target - nums[i]] = i

    for i in range(len(nums)):
        if nums[i] in diff and i != diff.get(nums[i]):  # someone needs me, and it's not me
            return [i, diff.get(nums[i])]


print(sol([2, 7, 11, 15], 9))   # [0, 1]
print(sol([3, 2, 4], 6))        # [1, 2]
print(sol([3, 3], 6))           # [0, 1]
print(sol([1, 1, 1, 4, 5], 9))  # [3, 4]