import unittest
from day02.solution import get_distance, rearrange

class ControlTests(unittest.TestCase):
    def test1(self):
        self.assertEqual(get_distance('roygbv'), 11)

    def test2(self):
        self.assertEqual(get_distance('vbgyor'), 30)

    def test3(self):
        self.assertEqual(get_distance('vvvvvv'), 35)

    def test1_rearranged(self):
        self.assertEqual(rearrange('rybryb'), 'rrbbyy')

    def test2_rearranged(self):
        self.assertEqual(rearrange('vrvbvg'), 'rvvvbg')

    def test1_max(self):
        self.assertEqual(get_distance('rrbbyy'), 32)
    
    def test2_max(self):
        self.assertEqual(get_distance('rvvvbg'), 33)    
    
    def test3_max(self):
        self.assertEqual(get_distance(rearrange('groovyyoyo')), 55)

    def test4_max(self):
        self.assertEqual(get_distance(rearrange('roygbvroygbvroygbv')), 103)

