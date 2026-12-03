import unittest
from day03.solution import count_squares, count_rotated_squares

one = ['#...#',
    '.....',
    '.....',
    '.....',
    '#...#']

two = ['....#..',
    '.......',
    '#......',
    '.......',
    '......#',
    '.......',
    '..#....']


class ControlTests(unittest.TestCase):
    def test1(self):
        self.assertEqual(count_squares(one), 1)

    def test2(self):
        self.assertEqual(count_rotated_squares(two), 1)