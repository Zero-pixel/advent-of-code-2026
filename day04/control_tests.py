import unittest
from day04.solution import shortest_sequence

barcodes_test = ['rgbrgbrgbr',
                '?rv',
                'o??v???y',
                '??bg?v??',
                '??b?????',
                '???']

class ControlTests(unittest.TestCase):
    def test(self):
        self.assertEqual(shortest_sequence(barcodes_test), 16)
