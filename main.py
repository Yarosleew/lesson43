from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters
import random

TOKEN = "8654471670:AAHhXLeZEN5jdMhaIJMATuTGdnf-8WQBjGM"




# /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Йо-хо-хо, партнере 🤠\n"
        "Ти потрапив на Дикий Захід!\n"
        "Напиши /help щоб побачити мої ковбойські команди."
    )




# /help
async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "/start — запустити бота\n"
        "/help — список команд\n"
        "/joke — ковбойський жарт\n"
        "/advice — ковбойська порада\n"
        "/duel — ковбойська дуель\n"
        "/horse — факт про коней\n"
        "/saloon — привітання з салуну\n"
        "/story — історія з Дикого Заходу"
    )

# /joke
async def joke(update: Update, context: ContextTypes.DEFAULT_TYPE):
    jokes = [
        "Чому ковбой не загубився в пустелі? Бо він знає всі стежки 🤠",
        "Мій кінь розумніший за мене… але нікому не кажи!",
        "Ковбой без капелюха — як кінь без підкови."
    ]
    await update.message.reply_text(random.choice(jokes))

# /advice
async def advice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    advice_list = [
        "Справжній ковбой ніколи не здається 🤠",
        "Тримай слово, партнере.",
        "Не бійся дороги — бійся стояти на місці."
    ]
    await update.message.reply_text(random.choice(advice_list))

# /duel
async def duel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Готуйся до дуелі! 🤠\n3... 2... 1... БАХ!")

# /horse
async def horse(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Мій кінь швидший за вітер прерій! 🐎")

# /saloon
async def saloon(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("Заходь у салун, друже! 🍻")

# /story
async def story(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Одного разу я їхав через пустелю…\n"
        "Сонце палало, вітер свистів, а попереду був тільки шлях 🤠"
    )

# відповіді на звичайні повідомлення
async def cowboy_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text
    await update.message.reply_text(f"Ну що, партнере 🤠 Ти сказав: {text}")

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("help", help_command))
app.add_handler(CommandHandler("joke", joke))
app.add_handler(CommandHandler("advice", advice))
app.add_handler(CommandHandler("duel", duel))
app.add_handler(CommandHandler("horse", horse))
app.add_handler(CommandHandler("saloon", saloon))
app.add_handler(CommandHandler("story", story))

app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, cowboy_reply))

print("Ковбой-бот запущений 🤠")
app.run_polling()