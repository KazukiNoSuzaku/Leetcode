# Author: Kaustav Ghosh
# Problem: Number of Laser Beams in a Bank
# Approach: A beam runs between two devices on different rows with no device on any row between them, so the rows holding no devices at all are simply invisible and the beams connect each row of devices to the next such row below it. Every device on the upper row pairs with every device on the lower one, so that pair of rows contributes the product of their two counts. Reducing each row to its device count and multiplying the counts of consecutive non-empty rows therefore totals every beam, which is one pass over the rows carrying only the previous non-empty count.

class Solution(object):
    def numberOfBeams(self, bank):
        """
        :type bank: List[str]
        :rtype: int
        """
        total = 0
        previous = 0
        for row in bank:
            devices = row.count('1')
            if devices == 0:
                continue
            total += previous * devices
            previous = devices
        return total
