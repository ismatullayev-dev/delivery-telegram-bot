import unittest,tempfile
from pathlib import Path
from storage import Store
from service import Delivery
class Tests(unittest.TestCase):
    def test_order(self):
        with tempfile.TemporaryDirectory() as d:
            s=Store(Path(d)/"test.db"); a=Delivery(s)
            a.add(1,"burger",2)
            a.checkout(1)
            self.assertEqual(s.orders(1)[0][1],50000)
            self.assertEqual(s.cart(1),{})
            self.assertEqual(s.orders(2),[])
            with self.assertRaises(ValueError): a.checkout(1)
    def test_validation(self):
        with tempfile.TemporaryDirectory() as d:
            a=Delivery(Store(Path(d)/"test.db"))
            with self.assertRaises(ValueError): a.add(1,"fake",1)
