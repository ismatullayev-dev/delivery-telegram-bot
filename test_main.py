from main import Orders
import unittest
class OrderTests(unittest.TestCase):
    def test_checkout(self):
        app=Orders(":memory:")
        app.handle(1,"/add 1")
        self.assertIn("35000",app.handle(1,"/cart"))
        self.assertIn("Order #1",app.handle(1,"/order Test address"))
        self.assertIn("Empty",app.handle(1,"/cart"))
    def test_isolation(self):
        app=Orders(":memory:")
        app.handle(1,"/add 2")
        self.assertIn("Empty",app.handle(2,"/cart"))
