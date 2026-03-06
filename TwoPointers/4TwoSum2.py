def twoSum2(nums, target):
    left, right = 0, len(nums) - 1

    while left < right:
        current_sum = nums[left] + nums[right]

        if current_sum == target:
            return [left + 1, right + 1]  # Return 1-based indices
        
        elif current_sum < target:
            left += 1
        else:
            right -= 1

    return []  # Return an empty list if no solution is found

# Example usage:
nums = [1,3,4,5,6, 11, 15]
target = 9
result = twoSum2(nums, target)
print(result)