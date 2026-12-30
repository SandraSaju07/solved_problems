class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        count = {}
        for a in arr:
            if a not in count:
                count[a] = 1

            else:
                count[a] += 1

        j = 0
        for cnt in count:
            if count[cnt] == 1:
                j += 1

                if j == k:
                    return cnt

        return ""