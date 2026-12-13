# Author: Kaustav Ghosh
# Problem: Abbreviating the Product of a Range
# Approach: Python carries integers of unbounded size, so the product is simply multiplied out exactly rather than tracked through logarithms and remainders, which removes every precision worry from a value that can run to tens of thousands of digits. Trailing zeros are then whatever the decimal form ends with, and stripping them leaves the significant digits; if ten or fewer remain the whole thing is reported, otherwise only the leading five and trailing five with an ellipsis between. The one accommodation is that recent interpreters cap how many digits an integer may be converted into text, which this product can exceed, so that cap is lifted where the interpreter provides the control and ignored where it does not exist.

import sys

try:
    sys.set_int_max_str_digits(0)
except AttributeError:
    pass


class Solution(object):
    def abbreviateProduct(self, left, right):
        """
        :type left: int
        :type right: int
        :rtype: str
        """
        product = 1
        for value in range(left, right + 1):
            product *= value

        text = str(product)
        significant = text.rstrip('0')
        zeros = len(text) - len(significant)
        if len(significant) <= 10:
            return significant + 'e' + str(zeros)
        return significant[:5] + '...' + significant[-5:] + 'e' + str(zeros)
