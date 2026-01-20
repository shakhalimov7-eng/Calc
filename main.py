import logging
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
import re

# Logging sozlamalari
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# /start buyrug'i uchun handler
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Salom! Men kalkulyator botman 🧮\n\n"
        "Menga matematik ifodalarni yuboring:\n"
        "Masalan: 50+50, 100-25, 10*5, 100/4\n\n"
        "Qo'llab-quvvatlanadigan amallar:\n"
        "+ (qo'shish)\n"
        "- (ayirish)\n"
        "* (ko'paytirish)\n"
        "/ (bo'lish)\n"
        "** (daraja)\n"
        "() (qavslar)"
    )

# Matematik ifodani hisoblash
async def calculate(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_input = update.message.text.strip()
    
    try:
        # Faqat ruxsat etilgan belgilarni tekshirish
        if not re.match(r'^[\d\s+\-*/()\.\*]+$', user_input):
            await update.message.reply_text(
                "❌ Xato! Faqat raqamlar va matematik amallardan foydalaning."
            )
            return
        
        # Ifodani hisoblash
        result = eval(user_input)
        
        # Natijani formatlash
        if isinstance(result, float):
            # Agar natija butun son bo'lsa, .0 ni olib tashlash
            if result.is_integer():
                result = int(result)
            else:
                result = round(result, 6)  # 6 xonagacha yaxlitlash
        
        await update.message.reply_text(f"📊 Natija: {result}")
        
    except ZeroDivisionError:
        await update.message.reply_text("❌ Xato! Nolga bo'lib bo'lmaydi.")
    except SyntaxError:
        await update.message.reply_text("❌ Xato! Ifoda noto'g'ri yozilgan.")
    except Exception as e:
        await update.message.reply_text(f"❌ Xato yuz berdi: {str(e)}")

# Asosiy funksiya
def main():
    # Bu yerga o'z bot tokeningizni qo'ying
    TOKEN = "8503981749:AAFoTPUke0G2h_Dd6weqGYNpRc69PmVynrQ"
    
    # Application yaratish
    application = Application.builder().token(TOKEN).build()
    
    # Handlerlarni qo'shish
    application.add_handler(CommandHandler("start", start))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, calculate))
    
    # Botni ishga tushirish
    print("Bot ishga tushdi...")
    application.run_polling(allowed_updates=Update.ALL_TYPES)

if __name__ == '__main__':
    main()