import unittest
from day05.solution import apnd, times, divide, replaces, octal, backspace

class ControlTests(unittest.TestCase):
    def test_apnd0(self):
        self.assertEqual(apnd(5, 0), 5)

    def test_apnd1(self):
        self.assertEqual(apnd(4, 6), 64)

    def test_times(self):
        self.assertEqual(times(3, 4), 12)

    def test_divide(self):
        self.assertEqual(divide(7, 118), 16)

    def test_replaces(self):
        self.assertEqual(replaces(1, 8, 101), 808)

    def test_octal(self):
        self.assertEqual(octal(123), 173)

    def test_bakcspace0(self):
        self.assertEqual(backspace(26), 2)
    
    def test_bakcspace1(self):
        self.assertEqual(backspace(6), 0)