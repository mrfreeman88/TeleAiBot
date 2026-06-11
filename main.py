from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    CommandHandler,
    ContextTypes,
    filters
)

from ai import ask_ai
from commands import handle_command
from config import BOT_TOKEN
import state


# =========================
# COMMAND HANDLER
# =========================
async def command_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text
    user_id = str(update.effective_user.id)

    response = handle_command(text, user_id)

    if response:
        await update.message.reply_text(response)


# =========================
# MESSAGE HANDLER
# =========================
async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):

    text = update.message.text or ""
    user_id = str(update.effective_user.id)

    print("MESSAGE:", text)

    if not state.AI_ENABLED:
        return

    if not text.strip():
        return

    try:
        ai_response = ask_ai(user_id, text)

        await update.message.reply_text(ai_response)

    except Exception as e:
        print("AI ERROR:", e)
        await update.message.reply_text("خطا در ارتباط با AI ❌")


# =========================
# APP
# =========================
app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", command_handler))
app.add_handler(CommandHandler("help", command_handler))
app.add_handler(CommandHandler("ping", command_handler))
app.add_handler(CommandHandler("ai", command_handler))
app.add_handler(CommandHandler("setprompt", command_handler))

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler))

print("BOT STARTED ✅")
app.run_polling()