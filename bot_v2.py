from storage import Store
from service import Delivery
from handlers import commands
from telegram_client import run
if __name__ == "__main__":
    run(commands(Delivery(Store())))
