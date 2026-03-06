from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = "8588899554:AAFRhTuZVs4PDSoTyCMH-MX_mpPAAXaomRE"

async def auto_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Massage Mere Pass Aa Chuka Hai Abhi Reply Kar Raha Hu Thoda Wait Karo")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT, auto_reply))

print("Bot chal raha hai...")
app.run_polling()
