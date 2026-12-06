import os
def token():
    value = os.getenv("BOT_TOKEN")
    if not value:
        raise RuntimeError("Set BOT_TOKEN before launching the bot")
    return value
