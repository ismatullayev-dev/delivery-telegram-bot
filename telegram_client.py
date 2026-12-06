from telegram.ext import Application, CommandHandler
from config import token

def run(commands):
    app = Application.builder().token(token()).build()
    for name, handler in commands.items():
        app.add_handler(CommandHandler(name, handler))
    app.run_polling()
