import bisect
import math
import random
from search import binary_search, lower_bound, upper_bound, search_rotated, sqrt_floor, find_peak

random.seed(3)
for _ in range(300):
    nums = sorted(random.sample(range(100), random.randint(1, 30)))
    target = random.randint(-5, 105)
    assert binary_search(nums, target) == (nums.index(target) if target in nums else -1)
    assert lower_bound(nums, target) == bisect.bisect_left(nums, target)
    assert upper_bound(nums, target) == bisect.bisect_right(nums, target)
    k = random.randint(0, len(nums) - 1)
    rotated = nums[k:] + nums[:k]
    assert search_rotated(rotated, target) == (rotated.index(target) if target in rotated else -1)
    peak = find_peak(rotated)
    assert (peak == 0 or rotated[peak - 1] < rotated[peak]) and (peak == len(rotated) - 1 or rotated[peak] > rotated[peak + 1])
for x in list(range(200)) + [10 ** 12, 10 ** 12 - 1]:
    assert sqrt_floor(x) == math.isqrt(x)
assert lower_bound([1, 2, 2, 2, 3], 2) == 1 and upper_bound([1, 2, 2, 2, 3], 2) == 4
print("all checks passed")
