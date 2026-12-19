import unittest
from connection import classify, scan

class TestConnection(unittest.TestCase):
    def test_candidate(self):
        self.assertEqual(len(classify([{'title':'Enscape - Project','pid':1}])), 1)
    def test_other(self):
        self.assertEqual(classify([{'title':'SketchUp','pid':1}]), [])
    def test_zero_pid(self):
        self.assertEqual(classify([{'title':'Enscape','pid':0}]), [])
    def test_empty(self):
        self.assertEqual(classify([]), [])
    def test_scan(self):
        self.assertIn(scan()['status'], ['ok','unsupported'])

if __name__=='__main__':
    unittest.main()
