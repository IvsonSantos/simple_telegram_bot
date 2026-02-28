from telegram.ext import ApplicationBuilder, MessageHandler, filters

TOKEN = ""

async def reply(update, context):
    await update.message.reply_text("Hello World")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT, reply))

print("Bot rodando para responder tudo...")

app.run_polling()