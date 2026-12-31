class Solution:
    def mySqrt(self, x: int) -> int:
        left = 0
        right = x

        while left <= right:
            mid = (left + right) // 2

            if mid * mid == x:
                return mid

            elif mid * mid < x:
                left = mid + 1

            else:
                right = mid - 1

        return right
obj = Solution()

print(obj.mySqrt(8))
print(obj.mySqrt(67))
print(obj.mySqrt(13))