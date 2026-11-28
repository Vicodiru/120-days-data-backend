"""Day 3: Lists and Slicing (Python Foundations)"""

nums = [10, 20, 30, 40, 50]
print(nums[0], nums[-1], nums[1:4], nums[::-1])
nums.append(60)
nums.remove(20)
print(nums, len(nums), sum(nums) / len(nums))
