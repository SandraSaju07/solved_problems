class Solution:
    def countSymmetricIntegers(self, low: int, high: int) -> int:
        count = 0

        for num in range(low, high+1):
            s = str(num)
            n = len(s)

            if n % 2 == 0:
                mid = n // 2

                if sum(map(int, s[:mid])) == sum(map(int, s[mid:])):
                    count += 1

        return count