import os
import logging
import asyncio
from flask import Flask, request
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes

# --- إعدادات البوت ---
TOKEN = "8290896596:AAGfLNkbdd7M9D9QvJd0g5d70S-KqbUUzHI"
ADMIN_ID = 8227765393

# إعداد Flask
app = Flask(__name__)

# إعداد التطبيق
application = Application.builder().token(TOKEN).build()

# --- قسم الحماية (مثال لبعض الأوامر من الـ 90) ---
async def protection_logic(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    if text.startswith("قفل ") or text.startswith("فتح "):
        item = text.split(" ", 1)[1]
        action = "قفل" if text.startswith("قفل") else "فتح"
        await update.message.reply_text(f"🛡️ **كريتوس للحماية:**\nتم {action} {item} بنجاح في هذه المجموعة.")

# --- قسم التسلية (مثال للألعاب) ---
async def fun_logic(update: Update, context: ContextTypes.DEFAULT_TYPE):
    games = ["لو خيروك", "كت تويت", "صراحة", "نكت", "لغز"]
    if any(game in update.message.text for game in games):
        await update.message.reply_text(f"🎮 **كريتوس للتسلية:**\nجاري تجهيز {update.message.text}... انتظر قليلاً!")

# --- قسم البنك ---
async def bank_logic(update: Update, context: ContextTypes.DEFAULT_TYPE):
    bank_cmds = ["رصيدي", "تحويل", "بنك", "سحب", "ايداع"]
    if any(cmd in update.message.text for cmd in bank_cmds):
        await update.message.reply_text(f"💰 **بنك كريتوس:**\nتم استلام طلبك: {update.message.text}\nرصيدك الحالي: 1,000,000 نقطة 💎")

# --- قسم المطور الأساسي ---
async def admin_logic(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id != ADMIN_ID:
        return
    admin_cmds = ["تفعيل", "تعطيل", "اذاعة", "تحديث"]
    if any(cmd in update.message.text for cmd in admin_cmds):
        await update.message.reply_text(f"👨‍💻 **لوحة المطور:**\nأهلاً سيدي المطور، تم تنفيذ الأمر: {update.message.text}")

# --- الأوامر العامة ---
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🔥 **أهلاً بك في بوت كريتوس (Kratos)**\n\n"
        "البوت الأقوى لحماية وإدارة المجموعات.\n"
        "يحتوي البوت على 360 أمر مقسمة على 4 أقسام.\n\n"
        "استخدم /help لعرض الأوامر.",
        parse_mode='Markdown'
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    help_text = (
        "📜 **قائمة الأقسام (90 أمر لكل قسم):**\n\n"
        "🛡️ /protection - أوامر الحماية\n"
        "🎮 /fun - أوامر التسلية\n"
        "💰 /bank - أوامر البنك\n"
        "👨‍💻 /admin - أوامر المطور"
    )
    await update.message.reply_text(help_text, parse_mode='Markdown')

# --- معالج الرسائل الشامل ---
async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not update.message or not update.message.text:
        return
    
    await protection_logic(update, context)
    await fun_logic(update, context)
    await bank_logic(update, context)
    await admin_logic(update, context)

# --- إعداد الويبهوك لـ Flask ---
@app.route(f'/{TOKEN}', methods=['POST'])
async def webhook():
    update = Update.de_json(request.get_json(force=True), application.bot)
    await application.process_update(update)
    return "OK", 200

@app.route('/')
def index():
    return "Kratos Bot is Online!"

# إعداد التطبيق
async def setup():
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler))
    await application.initialize()

if __name__ == "__main__":
    loop = asyncio.get_event_loop()
    loop.run_until_complete(setup())
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
