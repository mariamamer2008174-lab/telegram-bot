from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

TOKEN = 8594670500:AAGg-OK6TuiaQJ3qMZdd0iMQ-zE6KLPGtwY
ADMIN_ID = 6760176175

user_messages = {}

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    text = update.message.text

    if user.id == ADMIN_ID:
        if update.message.reply_to_message:
            original = update.message.reply_to_message.text
            user_id = user_messages.get(original)
            if user_id:
                await context.bot.send_message(chat_id=user_id, text=text)
    else:
        user_messages[text] = user.id
        await context.bot.send_message(
            chat_id=ADMIN_ID,
            text=f"📩 رسالة جديدة:\n{text}"
        )
        await update.message.reply_text("تم إرسال رسالتك ✅")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
app.run_polling()
