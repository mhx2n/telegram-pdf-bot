import telebot
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.colors import black, HexColor
import os

# ===== CONFIG =====
TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID"))

bot = telebot.TeleBot(TOKEN)

config = {
    "watermark": "SS PATHSHALA",
    "header": ["SS PATHSHALA", "রাবি মিনিপ মডেল টেস্ট"],
    "footer": "RU Dedicated Batch",
    "color": "#2E86C1"
}

questions = []

# ===== UTILS =====
def is_admin(message):
    return message.from_user.id == ADMIN_ID

# ===== COMMANDS =====
@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "✅ PDF Book Maker Bot Ready\n\n"
        "/new_book – নতুন বই শুরু\n"
        "/add – প্রশ্ন যোগ করুন\n"
        "/set_watermark TEXT\n"
        "/finish – PDF বানাও"
    )

@bot.message_handler(commands=["new_book"])
def new_book(message):
    if not is_admin(message):
        return
    questions.clear()
    bot.reply_to(message, "🆕 নতুন বই শুরু হয়েছে")

@bot.message_handler(commands=["set_watermark"])
def set_watermark(message):
    if not is_admin(message):
        return
    text = message.text.replace("/set_watermark", "").strip()
    if text:
        config["watermark"] = text
        bot.reply_to(message, f"✅ Watermark set: {text}")

@bot.message_handler(commands=["add"])
def add(message):
    if not is_admin(message):
        return
    bot.reply_to(
        message,
        "✍️ প্রশ্ন পাঠান এই ফরমেটে:\n\n"
        "Q: প্রশ্ন\n"
        "A) ...\n"
        "B) ...\n"
        "C) ...\n"
        "D) ...\n"
        "ANS: B"
    )
    bot.register_next_step_handler(message, save_question)

def save_question(message):
    questions.append(message.text)
    bot.reply_to(message, f"✅ Question added (Total: {len(questions)})")

@bot.message_handler(commands=["finish"])
def finish(message):
    if not is_admin(message):
        return

    if not questions:
        bot.reply_to(message, "❌ কোনো প্রশ্ন নেই")
        return

    file_name = "MCQ_Book.pdf"
    c = canvas.Canvas(file_name, pagesize=A4)
    width, height = A4

    y = height - 80
    c.setFillColor(HexColor(config["color"]))

    for line in config["header"]:
        c.drawCentredString(width / 2, y, line)
        y -= 18

    c.setFillColor(black)
    y -= 20

    for q in questions:
        for line in q.split("\n"):
            c.drawString(40, y, line)
            y -= 14
            if y < 60:
                c.showPage()
                y = height - 80

    c.setFont("Helvetica", 40)
    c.setFillColorRGB(0.9, 0.9, 0.9)
    c.drawCentredString(width / 2, height / 2, config["watermark"])

    c.save()

    bot.send_document(message.chat.id, open(file_name, "rb"))
    os.remove(file_name)

bot.infinity_polling()
@bot.message_handler(commands=["new_book"])
def new_book(message):
    if not is_admin(message):
        return
    questions.clear()
    bot.reply_to(message, "🆕 নতুন বই শুরু হয়েছে")

@bot.message_handler(commands=["set_watermark"])
def set_watermark(message):
    if not is_admin(message):
        return
    text = message.text.replace("/set_watermark", "").strip()
    if text:
        config["watermark"] = text
        bot.reply_to(message, f"✅ Watermark set: {text}")

@bot.message_handler(commands=["add"])
def add(message):
    if not is_admin(message):
        return
    bot.reply_to(
        message,
        "✍️ প্রশ্ন পাঠান এই ফরমেটে:\n\n"
        "Q: প্রশ্ন\n"
        "A) ...\n"
        "B) ...\n"
        "C) ...\n"
        "D) ...\n"
        "ANS: B"
    )
    bot.register_next_step_handler(message, save_question)

def save_question(message):
    questions.append(message.text)
    bot.reply_to(message, f"✅ Question added (Total: {len(questions)})")

@bot.message_handler(commands=["finish"])
def finish(message):
    if not is_admin(message):
        return

    if not questions:
        bot.reply_to(message, "❌ কোনো প্রশ্ন নেই")
        return

    file_name = "MCQ_Book.pdf"
    c = canvas.Canvas(file_name, pagesize=A4)
    width, height = A4

    y = height - 80
    c.setFillColor(HexColor(config["color"]))

    for line in config["header"]:
        c.drawCentredString(width / 2, y, line)
        y -= 18

    c.setFillColor(black)
    y -= 20

    for q in questions:
        for line in q.split("\n"):
            c.drawString(40, y, line)
            y -= 14
            if y < 60:
                c.showPage()
                y = height - 80

    c.setFont("Helvetica", 40)
    c.setFillColorRGB(0.9, 0.9, 0.9)
    c.drawCentredString(width / 2, height / 2, config["watermark"])

    c.save()

    bot.send_document(message.chat.id, open(file_name, "rb"))
    os.remove(file_name)

bot.infinity_polling()
