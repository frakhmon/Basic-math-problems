# Computes the digital root of a number by repeatedly summing
# its digits until a single-digit number is obtained.
# Example:
# 343 --> 3+4+3 = 10 --> 1+0 = 1
# so the digital root of 343 is 1.

class DigitalRoot:
    def __init__(self, n):
        self.n = n
    
    def sumOfDigits(self, m):
        digit_sum = 0
        
        while m:
            digit_sum += m % 10
            m //= 10
        
        return digit_sum

    def digital_root(self):
        res = self.sumOfDigits(self.n)
        
        while res > 9:
            res = self.sumOfDigits(res)
        
        return res

ex = DigitalRoot(343 ** 343)    # Correct answer is 1
print(ex.digital_root())