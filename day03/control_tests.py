import unittest
from day03.solution import count_squares

one = ['#...#',
    '.....',
    '.....',
    '.....',
    '#...#']

class ControlTests(unittest.TestCase):
    def test1(self):
        self.assertEqual(count_squares(one), 1)