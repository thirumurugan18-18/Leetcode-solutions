class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        positives = sorted(list(set([i for i in nums if i > 0])))
        target = 1
        for c in positives:
            if c == target:
                target += 1
            elif c > target:
                break
        return target
        