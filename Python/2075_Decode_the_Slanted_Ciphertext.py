# Author: Kaustav Ghosh
# Problem: Decode the Slanted Ciphertext
# Approach: The encoded string is the matrix read row by row, so its length divided by the row count gives the column count and any cell's character can be addressed directly without building the matrix at all. The original text was written along the downward-right diagonals, so recovering it means starting at each cell of the top row in turn and stepping down and right until falling off the bottom or the right edge, appending as it goes. The matrix was padded with spaces to fill the final diagonals and the original is stated to have no trailing spaces, so stripping spaces from the end of the reconstruction removes exactly the padding and leaves any spaces inside the text untouched.

class Solution(object):
    def decodeCiphertext(self, encodedText, rows):
        """
        :type encodedText: str
        :type rows: int
        :rtype: str
        """
        total = len(encodedText)
        if total == 0:
            return ''
        columns = total // rows
        pieces = []
        for start in range(columns):
            row = 0
            column = start
            while row < rows and column < columns:
                pieces.append(encodedText[row * columns + column])
                row += 1
                column += 1
        return ''.join(pieces).rstrip(' ')
