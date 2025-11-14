from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes
import requests

# ←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←
# ЗАМЕНИ ЭТИ ДВЕ СТРОКИ НА СВОИ!
TOKEN = '123456:ABC-DEF1234ghIkl-zyx57W2v1u123ew11'  # ← ТВОЙ ТОКЕН ОТ BOTFATHER
URL_MAKE = 'https://hook.eu1.make.com/abc123xyz'      # ← ТВОЙ ХУК ИЗ MAKE
# ←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←←

async def view1(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Переключаю вид 1...')
    requests.get(URL_MAKE, params={'action': 'view1'})

async def view2(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text('Переключаю вид 2...')
    requests.get(URL_MAKE, params={'action': 'view2'})

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler('view1', view1))
app.add_handler(CommandHandler('view2', view2))
app.run_polling()
