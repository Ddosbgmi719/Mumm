import time
import secrets
import asyncio

from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder, CommandHandler,
    CallbackQueryHandler, ContextTypes
)

# ================= CONFIG =================
BOT_TOKEN = "8460356033:AAEFsEyrQpTemTEdXNpQtvdH6BOAosOnvzE"
ADMINS = [5300034004]

MAX_DURATION = 600

# ================= STORAGE =================
valid_tokens = {}
logged_in_users = set()
banned_users = set()
all_users = set()

# ================= ADMIN CHECK =================
def is_admin(user_id):
    return user_id in ADMINS

# ================= UI =================
def main_menu(user_id):
    buttons = [
        [InlineKeyboardButton("🚀 START TEST", callback_data="run")],
        [InlineKeyboardButton("🔐 LOGIN", callback_data="login")],
        [InlineKeyboardButton("📊 STATUS", callback_data="status")],
        [InlineKeyboardButton("📞 SUPPORT", url="https://t.me/Bgmi_hacker661")]
    ]

    if is_admin(user_id):
        buttons.append([InlineKeyboardButton("👑 ADMIN PANEL", callback_data="admin")])

    return InlineKeyboardMarkup(buttons)

# ================= START =================
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if is_admin(user_id):
        logged_in_users.add(user_id)

    if user_id not in logged_in_users:
        keyboard = [
            [InlineKeyboardButton("💰 BUY ACCESS (@Bgmi_hacker661)", url="https://t.me/Bgmi_hacker661")],
            [InlineKeyboardButton("📞 CONTACT ADMIN", url="https://t.me/Bgmi_hacker661")]
        ]

        await update.message.reply_text(
            "🚫 PRIVATE SERVER HAI UDP 🎯🎮\n\n"
            "💀 FREE ME KUCH NHI MILEGA\n\n"
            "💰 BUY ACCESS FROM: @Bgmi_hacker661\n"
            "👑 ADMIN :- BLUR",
            reply_markup=InlineKeyboardMarkup(keyboard)
        )
        return

    role = "👑 ADMIN" if is_admin(user_id) else "👤 USER"

    await update.message.reply_text(
        f"🎛 BLUR CONTROL PANEL\n\n"
        f"👤 ID: {user_id}\n"
        f"🎭 Role: {role}\n"
        f"⚡ Status: ✅ ACTIVE",
        reply_markup=main_menu(user_id)
    )

# ================= BUTTON =================
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    user_id = query.from_user.id
    data = query.data

    if user_id in banned_users:
        await query.edit_message_text("🚫 You are banned")
        return

    if data == "login":
        await query.edit_message_text("Send:\n/login <token>")

    elif data == "run":
        if user_id not in logged_in_users:
            await query.edit_message_text("❌ ACCESS DENIED")
            return
        await query.edit_message_text("Use: /bgmi <ip> <port> <time>")

    elif data == "status":
        role = "👑 ADMIN" if is_admin(user_id) else "👤 USER"
        status = "✅ ACTIVE" if user_id in logged_in_users else "❌ NO ACCESS"
        await query.edit_message_text(
            f"📊 STATUS\n\n👤 ID: {user_id}\n🎭 {role}\n⚡ {status}"
        )

# ================= LOGIN =================
async def login(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    try:
        token = context.args[0]
    except:
        await update.message.reply_text("Use: /login <token>")
        return

    if token in valid_tokens:
        if time.time() > valid_tokens[token]:
            del valid_tokens[token]
            await update.message.reply_text("❌ Token expired")
            return

        del valid_tokens[token]
        logged_in_users.add(user_id)
        all_users.add(user_id)

        await update.message.reply_text("✅ Access Granted")
    else:
        await update.message.reply_text("❌ Invalid token")

# ================= SAFE BGMI SIMULATION =================
async def bgmi(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id

    if user_id not in logged_in_users:
        await update.message.reply_text("❌ ACCESS DENIED")
        return

    try:
        ip = context.args[0]
        port = int(context.args[1])
        duration = int(context.args[2])
    except:
        await update.message.reply_text("Use: /bgmi <ip> <port> <time>")
        return

    if duration > MAX_DURATION:
        await update.message.reply_text(f"Max time: {MAX_DURATION}s")
        return

    msg = await update.message.reply_text("⚡ Initializing...")

    for i in range(duration):
        await asyncio.sleep(1)

        progress = int((i + 1) / duration * 100)
        bar = "█" * (progress // 10) + "░" * (10 - (progress // 10))

        await msg.edit_text(
            f"🎮 BGMI TEST PANEL\n\n"
            f"🌐 Target: {ip}:{port}\n"
            f"[{bar}] {progress}%\n"
            f"⏳ Time: {duration - i}s"
        )

    await msg.edit_text(
        f"✅ TEST COMPLETED\n\n"
        f"🌐 Target: {ip}:{port}\n"
        f"⏱ Time: {duration}s\n\n"
        f"👑 @Bgmi_hacker661"
    )

# ================= ADMIN =================
async def gen(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not is_admin(update.effective_user.id):
        return

    token = secrets.token_hex(4)
    valid_tokens[token] = time.time() + 86400

    await update.message.reply_text(f"🔑 Token: {token}")

# ================= RUN =================
app = ApplicationBuilder().token(BOT_TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("login", login))
app.add_handler(CommandHandler("bgmi", bgmi))
app.add_handler(CommandHandler("gen", gen))

app.add_handler(CallbackQueryHandler(button_handler))

print("🤖 Bot running...")
app.run_polling()
