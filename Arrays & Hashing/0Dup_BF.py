
def contains_dup(nums):
  """Brute-force check for duplicates.
  Compare every pair of elements. Returns True as soon as a duplicate
  is found; otherwise returns False.

  Time complexity: O(n^2)
  Space complexity: O(1)
  """
  for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
      if nums[i] == nums[j]:
        return True
  return False

def contains_dup_set(nums):
  """Check for duplicates using a set.
  Iterate through the list and keep seen values in a set. If a value
  is already in the set, we've found a duplicate.
  Time complexity: O(n)
  Space complexity: O(n)
  """
  seen = set()
  for num in nums:
    if num in seen:
      return True
    seen.add(num)
  return False


if __name__ == "__main__":
  # Sample inputs to demonstrate both implementations
  tests = [
    [1, 2, 6, 7, 1],  # has duplicate (1)
    [1, 2, 3, 4],     # no duplicates
    [],               # empty list
    [5, 5, 5],        # all duplicates
  ]

  for nums in tests:
    print(f"Input: {nums}")
    print(f" Brute-force result: {contains_dup(nums)}")
    print(f" Set-based result:  {contains_dup_set(nums)}")
    print()