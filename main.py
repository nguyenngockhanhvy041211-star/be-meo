import os
from telegram import Update
from telegram import InlineKeyboardButton
from telegram import InlineKeyboardMarkup
from telegram.ext import Application
from telegram.ext import CommandHandler
from telegram.ext import CallbackQueryHandler
from telegram.ext import MessageHandler
from telegram.ext import filters
from telegram.ext import ContextTypes

TOKEN = os.environ.get("TOKEN")
ADMIN = 8837634266
STK = "1074715374"
NAME = "NGUYEN NGOC KHANH VY"

SP = {}
SP["knkai"] = ["Kn Kai", 5000]
SP["bkim"] = ["Bkim STXH", 10000]
SP["kcuong"] = ["KCuong STXH", 30000]
SP["hthoai"] = ["HThoai STXH", 45000]
SP["goi1nam"] = ["Goi 1 Nam", 50000]
SP["goivv"] = ["Goi Vinh Vien", 70000]
orders = {}

def make_qr(amount, info):
    u = "https://img.vietqr.io/image/"
    u += "VCB-" + STK + "-compact2.jpg"
    u += "?amount=" + str(amount)
    u += "&addInfo=" + info
    u += "&accountName=" + NAME
    return u

async def start(update, context):
    kb = []
    kb.append([InlineKeyboardButton(
        "Kn Kai - 5k", callback_data="buy_knkai")])
    kb.append([InlineKeyboardButton(
        "Bkim - 10k", callback_data="buy_bkim")])
    kb.append([InlineKeyboardButton(
        "KCuong - 30k", callback_data="buy_kcuong")])
    kb.append([InlineKeyboardButton(
        "HThoai - 45k", callback_data="buy_hthoai")])
    kb.append([InlineKeyboardButton(
        "Goi 1 Nam - 50k", callback_data="buy_goi1nam")])
    kb.append([InlineKeyboardButton(
        "Goi VV - 70k", callback_data="buy_goivv")])
    await update.message.reply_text(
        "Hi! Shop 3BIMEOF day!",
        reply_markup=InlineKeyboardMarkup(kb))

async def buy(update, context):
    q = update.callback_query
    await q.answer()
    key = q.data.replace("buy_", "")
    name = SP[key][0]
    price = SP[key][1]
    uid = q.from_user.id
    orders[uid] = name
    info = key + " " + str(uid)
    cap = "DON: " + name + "\n"
    cap += "GIA: " + str(price) + "d\n"
    cap += "VCB - " + STK + "\n"
    cap += NAME + "\n"
    cap += "ND: " + info + "\n"
    cap += "CK xong gui BILL vao day!"
    await q.message.reply_photo(
        photo=make_qr(price, info),
        caption=cap)

async def bill(update, context):
    u = update.message.from_user
    mon = orders.get(u.id, "Khong ro")
    cap = "CO DON MOI!\n"
    cap += "Khach: @" + str(u.username) + "\n"
    cap += "ID: " + str(u.id) + "\n"
    cap += "Mon: " + mon + "\n"
    cap += "Reply tin nay go /done"
    await context.bot.send_photo(
        chat_id=ADMIN,
        photo=update.message.photo[-1].file_id,
        caption=cap)
    await update.message.reply_text(
        "Shop da nhan bill, doi 1-2p nha!")

async def done(update, context):
    if update.message.from_user.id != ADMIN:
        return
    if not update.message.reply_to_message:
        await update.message.reply_text(
            "Reply vao bill roi go /done!")
        return
    txt = update.message.reply_to_message.caption
    tid = int(txt.split("ID: ")[1].split("\n")[0])
    await context.bot.send_message(
        chat_id=tid,
        text="DONE DON! Shop da giao acc roi!")
    await update.message.reply_text("Da DONE!")

app = Application.builder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("done", done))
app.add_handler(CallbackQueryHandler(buy, pattern="^buy_"))
app.add_handler(MessageHandler(filters.PHOTO, bill))
app.run_polling()
