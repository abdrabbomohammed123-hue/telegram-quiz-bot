import asyncio

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    MessageHandler,
    ContextTypes,
    filters,
)

TOKEN = "8961632990:AAFz8AB10M46sUiTl3mKiPds6uh68IShZio"


async def handle(update: Update, context: ContextTypes.DEFAULT_TYPE):

    if not update.message:
        return

    text = update.message.text

    if not text:
        return

    text = text.strip()

    quizzes = text.split("\n\n")

    for quiz in quizzes:

        lines = quiz.split("\n")

        if len(lines) < 4:
            continue

        question = lines[0]

        options = lines[1:-1]

        try:
            correct_option = int(lines[-1]) - 1
        except:
            continue

        try:
            await context.bot.send_poll(
                chat_id=update.effective_chat.id,
                question=question,
                options=options,
                type="quiz",
                correct_option_id=correct_option,
                is_anonymous=True,
            )

            # منع Rate Limit
            await asyncio.sleep(2)

        except Exception as e:
            print(e)


app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(
    MessageHandler(filters.TEXT, handle)
)

print("Bot is running...")

app.run_polling()