
def two_sum(numbers, target):
    num_dict = {}
    for i, num in enumerate(numbers):
        complement = target - num
        if complement in num_dict:
            return [num_dict[complement], i]
        num_dict[num] = i
    return []


# Example usage:
numbers = [2, 11, 7, 15]
target = 9
result = two_sum(numbers, target)
print(result)