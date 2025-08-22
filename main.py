from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

# --- Bot Config ---
BOT_TOKEN = "7674186731:AAEyKqXWwSFOCAMFP7wS3kx94p4_85MjbNY"

# --- Start Command ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Hello! Bot chal raha hai ✅")

# --- Main Function ---
def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    print("🚀 Bot started...")
    app.run_polling()

if __name__ == "__main__":
    main()
