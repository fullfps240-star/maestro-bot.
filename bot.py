import asyncio
import random

from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo,
)

# Твой токен
import os
TOKEN = os.getenv("BOT_TOKEN")

# Твоя ссылка на GitHub Pages
APP_URL = "https://vadim1700.github.io/Web_snos_osn/" 

bot = Bot(token=TOKEN)
dp = Dispatcher()


class Snos(StatesGroup):
    waiting_username = State()


STATUSES = [
    "🔎 Поиск аккаунта в базе...",
    "📡 Подключение к серверам...",
    "🔐 Анализ данных профиля...",
    "📨 Отправка жалоб...",
    "⚙️ Обработка запросов...",
    "🛡 Обход защиты...",
    "📊 Сбор доказательств...",
    "🚫 Блокировка активности...",
    "❄️ Заморозка аккаунта...",
    "✅ Завершение процесса...",
]


def bar(percent: int) -> str:
    filled = percent // 10
    return "🟩" * filled + "⬜️" * (10 - filled) + f" {percent}%"


def render(username: str, percent: int) -> str:
    status = STATUSES[min(percent // 10, len(STATUSES) - 1)]
    return f"🏴 Снос {username}\n\n{status}\n\n{bar(percent)}"


# --- ПРИВЕТСТВИЕ ---
@dp.message(CommandStart())
async def start_cmd(message: types.Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Открыть веб-приложение", web_app=WebAppInfo(url=APP_URL))]
    ])
    
    await message.answer("Добро пожаловать!", reply_markup=kb)
    await message.answer("Нужна поддержка? Пишите сюда:\n@Technical_helpers")


# --- ПОДПИСКА (НОВЫЙ ТЕКСТ) ---
@dp.message(Command("product"))
async def product_cmd(message: types.Message):
    text = (
        "╔════════════════════╗\n"
        "✅ ПОДПИСКА ОПЛАЧЕНА\n"
        "╚════════════════════╝\n"
        "💎 MAESTROCHECK_BOT работает для вас!\n"
        "🙌 Пользуйтесь на здоровье! ❤️"
    )
    await message.answer(text)


# --- СНОС ---
@dp.message(Command("snos"))
async def snos_cmd(message: types.Message, state: FSMContext):
    await message.answer("🏴 отправьте @username обидчика:")
    await state.set_state(Snos.waiting_username)


@dp.message(Snos.waiting_username)
async def process_username(message: types.Message, state: FSMContext):
    username = (message.text or "").strip()
    if not username.startswith("@") or len(username) < 2:
        await message.answer("Отправьте юзернейм в формате @username")
        return

    await state.clear()

    # Ускоренные паузы (3-6 секунд)
    total_time = random.uniform(3, 6)
    weights = [random.uniform(0.3, 2.0) for _ in range(10)]
    delays = [total_time * w / sum(weights) for w in weights]

    msg = await message.answer(render(username, 0))

    for i, percent in enumerate(range(10, 101, 10)):
        await asyncio.sleep(delays[i])
        await msg.edit_text(render(username, percent))

    # Удаляем сообщение с прогресс-баром
    await msg.delete()
    
    # Отправляем финальное сообщение
    await message.answer(f'Поздравляю, данный аккаунт успешно заморожен "{username}" с помощью MaestroCheck_bot❄️')


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
