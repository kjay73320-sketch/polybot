import requests
import time
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

TOKEN = 7916307801:AAHzioJyqEbWzdr2HAR6r5TS0b6Hz1R2TOw

# Simple Polymarket fetch
def get_polymarket_data():
    try:
        response = requests.get("https://gamma-api.polymarket.com/markets")
        data = response.json()
        return data[:5]  # top 5 markets
    except:
        return []

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("🚀 PolyBot is live!\nUse /markets to see top markets.")

async def markets(update: Update, context: ContextTypes.DEFAULT_TYPE):
    markets = get_polymarket_data()
    if not markets:
        await update.message.reply_text("Couldn't fetch markets.")
        return

    message = "🔥 Top Markets:\n\n"
    for market in markets:
        message += f"{market['question']}\n"
        message += f"Yes: {market['outcomes'][0]['price']} | No: {market['outcomes'][1]['price']}\n\n"

    await update.message.reply_text(message)

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("markets", markets))

print("Bot running...")
app.run_polling()
