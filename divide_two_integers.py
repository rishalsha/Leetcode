
class Solution:
    def divide(self, dividend: int, divisor: int) -> int:

        INT_MAX = 2**31 - 1
        INT_MIN = -2**31

        # Determine sign
        negative = (dividend < 0) != (divisor < 0)

        dividend = abs(dividend)
        divisor = abs(divisor)

        quotient = 0

        while dividend >= divisor:

            temp = divisor
            multiple = 1

            while (temp << 1) <= dividend:
                temp <<= 1
                multiple <<= 1

            dividend -= temp
            quotient += multiple

        if negative:
            quotient = -quotient

        # Clamp to 32-bit signed integer range
        if quotient < INT_MIN:
            return INT_MIN

        if quotient > INT_MAX:
            return INT_MAX

        return quotient
