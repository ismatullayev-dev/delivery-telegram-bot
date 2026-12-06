from catalog import PRODUCTS, total
class Delivery:
    def __init__(self, store): self.store=store
    def add(self, uid, product, qty):
        if product not in PRODUCTS or not 1 <= qty <= 20: raise ValueError("Invalid product or quantity (1–20)")
        self.store.add(uid,product,qty)
    def checkout(self, uid): return self.store.checkout(uid,total)
