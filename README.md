# Yetkazib berish boti — V2.0

Ismatullayev Kamronbekning dastlabki loyiha g‘oyasi asosida qayta tiklangan amaliy loyiha.

## Imkoniyatlar
Mahsulotlar katalogi, savat, buyurtmani tasdiqlash, tarixi va har bir foydalanuvchi uchun SQLite bazasi. Haqiqiy to‘lov yo‘q.

Buyruqlar: /catalog, /add burger 2, /cart, /checkout, /orders.

## Fayllar tuzilishi
bot_v2.py, catalog.py, config.py, handlers.py, service.py, storage.py, telegram_client.py, test_v2.py.

Sozlamalar, ulanish, buyruqlar, asosiy mantiq va testlar alohida fayllarda. Avvalgi dastur saqlangan.

## Ishga tushirish
Python 3.10+.
```bash
pip install -r requirements.txt
```
BotFather bergan tokenni BOT_TOKEN muhit o‘zgaruvchisida sozlang. Tokenni GitHub’ga yuklamang.
```bash
python bot_v2.py
python -m unittest discover -v
```

Ishlaydigan Telegram bot uchun token va internet kerak.
