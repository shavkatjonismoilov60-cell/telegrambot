from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

TOKEN = "8370589984:AAFEnndkrmKGhDRXvSlf6go5EEJGI_jeQjY"
ADMIN_ID = 1614714300

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        ["⭐ Telegram Stars", "💎 Telegram Premium"],
        ["📜 Qoidalar", "📞 Admin"]
    ]
    await update.message.reply_text(
        "Assalomu alaykum!\nKerakli bo‘limni tanlang 👇",
        reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True)
    )

async def handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text

    if text == "⭐ Telegram Stars":
        keyboard = [["100 ⭐", "500 ⭐"], ["1000 ⭐"], ["⬅️ Orqaga"]]
        await update.message.reply_text("Stars miqdorini tanlang:", reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True))

    elif text == "💎 Telegram Premium":
        keyboard = [["1 oy", "3 oy"], ["12 oy"], ["⬅️ Orqaga"]]
        await update.message.reply_text("Premium muddatini tanlang:", reply_markup=ReplyKeyboardMarkup(keyboard, resize_keyboard=True))

    elif text in ["100 ⭐", "500 ⭐", "1000 ⭐", "1 oy", "3 oy", "12 oy"]:
        context.user_data["product"] = text
        await update.message.reply_text("Telegram username ni kiriting (masalan: @user):")

    elif "product" in context.user_data:
        username = text
        product = context.user_data["product"]

        order = (
            "🛒 YANGI BUYURTMA\n\n"
            f"📦 Mahsulot: {product}\n"
            f"👤 Username: {username}\n"
            f"🆔 User ID: {update.effective_user.id}"
        )

        await context.bot.send_message(chat_id=ADMIN_ID, text=order)
        await update.message.reply_text("✅ Buyurtma qabul qilindi!\nAdmin tez orada bog‘lanadi.")
        context.user_data.clear()

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handler))

print("Bot ishga tushdi...")
app.run_polling()
