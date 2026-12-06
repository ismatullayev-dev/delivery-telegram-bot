import json
import os
import time
import urllib.request
import urllib.parse
import sqlite3

def api(method, **data):
    token = os.environ["BOT_TOKEN"]
    req = urllib.request.Request(
        f"https://api.telegram.org/bot{token}/{method}",
        json.dumps(data).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=40) as response:
        result = json.load(response)
    if not result["ok"]:
        raise RuntimeError("Telegram API error")
    return result["result"]

def run(handler):
    offset = 0
    while True:
        try:
            updates = api("getUpdates", offset=offset, timeout=25)
            for update in updates:
                offset = update["update_id"] + 1
                msg = update.get("message", {})
                if msg.get("chat", {}).get("type") != "private":
                    continue
                chat = msg["chat"]["id"]
                try:
                    reply = handler(chat, msg.get("text", ""))
                    api("sendMessage", chat_id=chat, text=reply[:4000])
                except Exception:
                    api("sendMessage", chat_id=chat, text="Request failed. Please retry.")
        except (OSError, RuntimeError, ValueError):
            time.sleep(3)

CATALOG = {"1": ("Burger", 35000), "2": ("Pizza", 65000), "3": ("Salad", 25000)}

class Orders:
    def __init__(self, path="orders.sqlite"):
        self.db = sqlite3.connect(path)
        self.db.execute("CREATE TABLE IF NOT EXISTS orders (id INTEGER PRIMARY KEY, chat INTEGER, items TEXT, total INTEGER, address TEXT)")
        self.carts = {}
    def handle(self, chat, text):
        cart = self.carts.setdefault(chat, [])
        cmd, _, arg = text.strip().partition(" ")
        if cmd in ("/start", "/menu"):
            return "Delivery menu\n" + "\n".join(f"{k}: {v[0]} — {v[1]} UZS" for k,v in CATALOG.items()) + "\n/add 1 | /cart | /order address | /clear"
        if cmd == "/add" and arg in CATALOG:
            cart.append(arg)
            return "Added " + CATALOG[arg][0]
        if cmd == "/clear":
            cart.clear()
            return "Cart cleared."
        total = sum(CATALOG[k][1] for k in cart)
        items = ", ".join(CATALOG[k][0] for k in cart)
        if cmd == "/cart":
            return f"{items or 'Empty cart'} — {total} UZS"
        if cmd == "/order" and cart and arg.strip():
            with self.db:
                cursor = self.db.execute("INSERT INTO orders(chat,items,total,address) VALUES(?,?,?,?)", (chat,items,total,arg.strip()))
            cart.clear()
            return f"Order #{cursor.lastrowid} saved. Total: {total} UZS. Demo only; no payment or real delivery."
        if cmd == "/orders" and str(chat) == os.getenv("ADMIN_CHAT_ID"):
            rows = self.db.execute("SELECT id,items,total FROM orders ORDER BY id DESC LIMIT 20").fetchall()
            return "\n".join(f"#{i}: {s} — {t} UZS" for i,s,t in rows) or "No orders."
        return "Use /menu, /add 1, /cart, /order address or /clear."

if __name__ == "__main__":
    run(Orders().handle)
