# delivery-telegram-bot

AI-assisted Python learning project for Ismatullayev Kamronbek.

Delivery catalog, cart, checkout, SQLite order history and admin order list. Demo only; no payment or real delivery. Set ADMIN_CHAT_ID to enable /orders.

## Run
Python 3.10+, no external packages. Create a bot with BotFather and set BOT_TOKEN as an environment variable. Never commit tokens.

```bash
python main.py
```

## Tests
```bash
python -m unittest -v
```

Live Telegram integration requires your own token and internet; unit tests run offline.
