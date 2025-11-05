from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, ContextTypes
import os

# Ambil token dari environment variable (aman untuk deploy)
BOT_TOKEN = os.environ["BOT_TOKEN"]
REF_LINK = "https://t.me/XCXWalletbot?start=6278646584"

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = (
        "🔐 **XCX Wallet – Dompet Crypto & Game Kasino!**\n\n"
        "Klik tombol di bawah untuk buka bot dengan referral kami — "
        "dan klaim bonus sambutan otomatis! 🎁"
    )
    keyboard = [[InlineKeyboardButton("🚀 Buka XCX Wallet", url=REF_LINK)]]
    await update.message.reply_text(
        msg,
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode="Markdown"
    )

if __name__ == "__main__":
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    print("✅ Bot XCX Promo siap jalan!")
    app.run_polling()
