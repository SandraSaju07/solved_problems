class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        from collections import Counter
        counter = Counter(arr)

        for s in arr:
            if counter[s] == 1:
                k -= 1

                if k == 0:
                    return s

        return ""