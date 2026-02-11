import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.filters import Command

TOKEN = "YOUR_BOT_TOKEN"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Quiz savollari
quiz_questions = [
    {
        "question": "Python qaysi turdagi til?",
        "options": ["Compiled", "Interpreted", "Assembly"],
        "answer": "Interpreted"
    },
    {
        "question": "Django nima?",
        "options": ["Framework", "Database", "Game"],
        "answer": "Framework"
    }
]

user_data = {}

@dp.message(Command("start"))
async def start_quiz(message: types.Message):
    user_data[message.from_user.id] = {
        "score": 0,
        "question_index": 0
    }
    await send_question(message)


async def send_question(message: types.Message):
    user = user_data[message.from_user.id]
    question_index = user["question_index"]

    if question_index >= len(quiz_questions):
        await message.answer(
            f"Quiz tugadi 🎉\nNatija: {user['score']}/{len(quiz_questions)}"
        )
        return

    question = quiz_questions[question_index]

    keyboard = ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text=opt)] for opt in question["options"]],
        resize_keyboard=True
    )

    await message.answer(question["question"], reply_markup=keyboard)


@dp.message()
async def check_answer(message: types.Message):
    user = user_data.get(message.from_user.id)

    if not user:
        return

    question_index = user["question_index"]
    question = quiz_questions[question_index]

    if message.text == question["answer"]:
        user["score"] += 1
        await message.answer("✅ To‘g‘ri!")
    else:
        await message.answer(f"❌ Noto‘g‘ri! To‘g‘ri javob: {question['answer']}")

    user["question_index"] += 1
    await send_question(message)


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
