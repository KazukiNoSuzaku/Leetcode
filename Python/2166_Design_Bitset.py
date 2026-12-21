# Author: Kaustav Ghosh
# Problem: Design Bitset
# Approach: Flipping every bit must not cost a pass over the whole set, since it can be called as often as any other operation, so the bits are stored as written while a single flag records whether the stored values are currently to be read inverted. A bit's true value is then its stored value combined with that flag, which means setting or clearing one bit is still a single write once the flag has been accounted for, and flipping is just toggling the flag. The number of true ones is carried alongside so that the three summary queries answer immediately, and a flip turns that count into its complement against the size. Only the text rendering has to walk the bits, and the statement limits that to a handful of calls.

class Bitset(object):

    def __init__(self, size):
        """
        :type size: int
        """
        self.size = size
        self.bits = [0] * size
        self.ones = 0
        self.inverted = 0

    def fix(self, idx):
        """
        :type idx: int
        :rtype: None
        """
        wanted = 1 ^ self.inverted
        if self.bits[idx] != wanted:
            self.bits[idx] = wanted
            self.ones += 1

    def unfix(self, idx):
        """
        :type idx: int
        :rtype: None
        """
        wanted = self.inverted
        if self.bits[idx] != wanted:
            self.bits[idx] = wanted
            self.ones -= 1

    def flip(self):
        """
        :rtype: None
        """
        self.inverted ^= 1
        self.ones = self.size - self.ones

    def all(self):
        """
        :rtype: bool
        """
        return self.ones == self.size

    def one(self):
        """
        :rtype: bool
        """
        return self.ones > 0

    def count(self):
        """
        :rtype: int
        """
        return self.ones

    def toString(self):
        """
        :rtype: str
        """
        shift = self.inverted
        return ''.join(str(bit ^ shift) for bit in self.bits)


# Your Bitset object will be instantiated and called as such:
# obj = Bitset(size)
# obj.fix(idx)
# obj.unfix(idx)
# obj.flip()
# param_4 = obj.all()
# param_5 = obj.one()
# param_6 = obj.count()
# param_7 = obj.toString()
