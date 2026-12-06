from catalog import PRODUCTS,total
def commands(service):
    async def start(u,c): await u.message.reply_text("/catalog /add burger 2 /cart /checkout /orders")
    async def catalog(u,c): await u.message.reply_text("\n".join(f"{k}: {v.price:,} UZS" for k,v in PRODUCTS.items()))
    async def add(u,c):
        try:
            key,qty=c.args
            service.add(u.effective_user.id,key,int(qty))
            await u.message.reply_text("Added")
        except ValueError as exc: await u.message.reply_text(str(exc))
    async def cart(u,c):
        items=service.store.cart(u.effective_user.id)
        await u.message.reply_text(f"{items} | Total: {total(items):,} UZS")
    async def checkout(u,c):
        try: await u.message.reply_text(f"Demo order #{service.checkout(u.effective_user.id)} created. No payment collected.")
        except ValueError as exc: await u.message.reply_text(str(exc))
    async def orders(u,c): await u.message.reply_text(str(service.store.orders(u.effective_user.id)))
    return {"start":start,"catalog":catalog,"add":add,"cart":cart,"checkout":checkout,"orders":orders}
