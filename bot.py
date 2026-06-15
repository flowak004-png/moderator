import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

# =============================================
# SOZLAMALAR - O'ZINGIZ O'ZGARTIRING
# =============================================

BOT_TOKEN = "BU_YERGA_BOT_TOKEN_KIRITING"

# Taqiqlangan so'zlar ro'yxati (kichik harfda yozing)
BANNED_WORDS = [
    "spam",
    "reklama",
    "casino",
    "pornо",
    # ... qo'shimcha so'zlar qo'shing
]

# Ogohlantirish xabari yuborilsinmi?
SEND_WARNING = True
WARNING_MESSAGE = "⚠️ Xabaringiz o'chirildi (taqiqlangan so'z)"

# =============================================

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)
logger = logging.getLogger(__name__)


async def check_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    message = update.message
    if not message or not message.text:
        return

    text = message.text.lower()

    for word in BANNED_WORDS:
        if word.lower() in text:
            try:
                await message.delete()
                logger.info(f"Xabar o'chirildi: '{word}' so'zi topildi. Foydalanuvchi: {message.from_user.username}")

                if SEND_WARNING:
                    warning = await context.bot.send_message(
                        chat_id=message.chat_id,
                        text=f"{WARNING_MESSAGE}\nFoydalanuvchi: @{message.from_user.username or message.from_user.first_name}"
                    )
                    # 5 sekunddan keyin ogohlantirish xabarini ham o'chirish
                    import asyncio
                    await asyncio.sleep(5)
                    await warning.delete()

            except Exception as e:
                logger.error(f"Xabarni o'chirishda xato: {e}")
            break


def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, check_message))
    
    logger.info("Bot ishga tushdi...")
    app.run_polling()


if __name__ == "__main__":
    main()
