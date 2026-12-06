import sqlite3
from contextlib import closing
class Store:
    def __init__(self, path="delivery_v2.db"):
        self.path = path
        with closing(sqlite3.connect(path)) as db, db:
            db.executescript("CREATE TABLE IF NOT EXISTS cart (uid INTEGER, item TEXT, qty INTEGER, PRIMARY KEY(uid,item)); CREATE TABLE IF NOT EXISTS orders(id INTEGER PRIMARY KEY, uid INTEGER, items TEXT, total INTEGER, status TEXT DEFAULT 'pending');")
    def add(self, uid, item, qty):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("INSERT INTO cart VALUES(?,?,?) ON CONFLICT(uid,item) DO UPDATE SET qty=qty+excluded.qty",(uid,item,qty))
    def cart(self, uid):
        with closing(sqlite3.connect(self.path)) as db:
            return dict(db.execute("SELECT item,qty FROM cart WHERE uid=?",(uid,)))
    def checkout(self, uid, pricing):
        import json
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("BEGIN IMMEDIATE")
            items=dict(db.execute("SELECT item,qty FROM cart WHERE uid=?",(uid,)))
            if not items: raise ValueError("Cart is empty")
            order=db.execute("INSERT INTO orders(uid,items,total) VALUES(?,?,?)",(uid,json.dumps(items),pricing(items))).lastrowid
            db.execute("DELETE FROM cart WHERE uid=?",(uid,))
            return order
    def orders(self, uid):
        with closing(sqlite3.connect(self.path)) as db:
            return db.execute("SELECT id,total,status FROM orders WHERE uid=? ORDER BY id DESC",(uid,)).fetchall()
