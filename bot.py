import os
import asyncio
import random
import urllib.parse

from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command, CommandStart
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo,
    CallbackQuery,
    FSInputFile
)

# Токен
TOKEN = os.getenv("BOT_TOKEN") or "9269496304:AAFXiLM67N7Lmrdo5-55dkPUTdILbWg_eFw"

# Твоя ссылка на GitHub Pages
APP_URL = "https://vadim1700.github.io/Web_snos_osn/" 

bot = Bot(token=TOKEN)
dp = Dispatcher()


# --- СОСТОЯНИЯ ---
class Snos(StatesGroup):
    waiting_username = State()

class Probiv(StatesGroup):
    waiting_target = State()


# --- ДАННЫЕ ДЛЯ СНОСА ---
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

# --- ФЕЙКОВЫЕ ДАННЫЕ ДЛЯ ПРОБИВА ---
FAKE_NAMES = [
    "Александр Иванов", "Дмитрий Смирнов", "Максим Кузнецов",
    "Сергей Попов", "Андрей Васильев", "Алексей Петров",
    "Артём Соколов", "Илья Михайлов", "Кирилл Новиков", "Михаил Фёдоров"
]

FAKE_PHONES = ["+7916XXXXXXX", "+7926XXXXXXX", "+7978XXXXXXX", "+7903XXXXXXX"]
FAKE_EMAILS = ["ivan.petrov@mail.ru", "alex.smirnov@gmail.com", "m.ivanova@yandex.ru", "d.kozlov@inbox.ru"]
FAKE_IPS = ["95.24.12.44", "178.66.102.11", "212.45.98.3", "89.109.55.201"]

FAKE_ADDRESSES = [
    "г. Москва, ул. Тверская, д. 12", "г. Санкт-Петербург, Невский проспект, д. 45",
    "г. Новосибирск, ул. Ленина, д. 28", "г. Екатеринбург, ул. Малышева, д. 51",
    "г. Казань, ул. Баумана, д. 15", "г. Нижний Новгород, ул. Большая Покровская, д. 32",
    "г. Владивосток, ул. Светланская, д. 18", "г. Сочи, ул. Навагинская, д. 9",
    "г. Омск, ул. Ленина, д. 24", "г. Ростов-на-Дону, ул. Большая Садовая, д. 40"
]

FAKE_PHONES_MODELS = [
    "Apple iPhone 15 Pro Max", "Samsung Galaxy S24 Ultra", "Google Pixel 8 Pro",
    "Xiaomi 14 Ultra", "OnePlus 12", "HUAWEI P60 Pro",
    "REDMI Note 13 Pro+", "POCO F6 Pro", "HUAWEI Mate 60 Pro", "REDMI K70 Pro"
]

FAKE_BIRTHDATES = [
    "2000.03.14", "2001.07.22", "2002.11.05", "2003.01.30", "2004.06.18",
    "2005.09.09", "2006.12.25", "2007.04.02", "2008.08.16", "2009.10.07"
]

FAKE_ALTS = [
    "s1lentwave", "darkluv", "voidrunner", "404angel", "midnightx", 
    "blvckwave", "4amvoid", "notyourghost", "whoisnvr", "lowkeyvibe"
]

# Список локаций для слежки
FAKE_LOCATIONS = [
    "ТЦ «Авиапарк», Москва", "Станция метро «Невский проспект», СПб",
    "Кофейня «Шоколадница» на Тверской", "Парк Горького, центральный вход",
    "Аэропорт Пулково, терминал 1", "Ресторан «Восход», Казань",
    "Фитнес-клуб «World Class», Екатеринбург", "Кинотеатр «Октябрь», Москва"
]


# --- ФУНКЦИИ ---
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


# --- ПОДПИСКА ---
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

    total_time = random.uniform(3, 6)
    weights = [random.uniform(0.3, 2.0) for _ in range(10)]
    delays = [total_time * w / sum(weights) for w in weights]

    msg = await message.answer(render(username, 0))

    for i, percent in enumerate(range(10, 101, 10)):
        await asyncio.sleep(delays[i])
        await msg.edit_text(render(username, percent))

    await msg.delete()
    await message.answer(f'Поздравляю, данный аккаунт успешно заморожен "{username}" с помощью MaestroCheck_bot❄️')


# --- ПРОБИВ ---
@dp.message(Command("probiv"))
async def probiv_cmd(message: types.Message, state: FSMContext):
    await message.answer("🕵️‍♂️ Введите @username цели для пробива:")
    await state.set_state(Probiv.waiting_target)


@dp.message(Probiv.waiting_target)
async def process_probiv(message: types.Message, state: FSMContext):
    target = (message.text or "").strip()
    if not target.startswith("@"):
        await message.answer("Отправьте юзернейм в формате @username:")
        return

    await state.clear()

    loading_msg = await message.answer("📡 Подключение к теневым серверам...")
    await asyncio.sleep(1.5)
    await loading_msg.edit_text("🗄 Поиск по слитым базам данных...")
    await asyncio.sleep(1.5)
    await loading_msg.edit_text("🔓 Дешифровка хэшей...")
    await asyncio.sleep(1.5)
    await loading_msg.delete()

    # Генерируем фейковые данные
    name = random.choice(FAKE_NAMES)
    phone = random.choice(FAKE_PHONES)
    email = random.choice(FAKE_EMAILS)
    ip = random.choice(FAKE_IPS)
    address = random.choice(FAKE_ADDRESSES)
    model = random.choice(FAKE_PHONES_MODELS)
    birthdate = random.choice(FAKE_BIRTHDATES)
    
    alts = random.sample(FAKE_ALTS, 3)
    alts_str = " ".join([f"@{alt}" for alt in alts])

    # Сохраняем цель в состояние, чтобы кнопка знала, для кого делать отчет
    await state.update_data(target=target)

    # Отчет
    report = (
        f"👤 ЦЕЛЬ: {target}\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"📄 <b>Личные данные:</b>\n"
        f"ФИО: {name}\n"
        f"Дата рожд: {birthdate}\n"
        f"Адрес: {address}\n"
        f"📱 <b>Контакты:</b>\n"
        f"Тел: <tg-spoiler>{phone}</tg-spoiler>\n"
        f"Email: {email}\n\n"
        f"🌐 <b>Сеть и доступы:</b>\n"
        f"Основной аккаунт {target}\n"
        f"Неосновные аккаунты {alts_str}\n"
        f"IP: {ip}\n"
        f"Устройство: {model}\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"✅ Пробив выполнен через <b>\"MaestroCheck_bot\"</b>"
    )

    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="𝗢𝘁𝗸𝗿𝘆𝘁ь 𝗽𝗼𝗹𝗻𝘆𝗶 𝗼𝘁𝗰𝗵𝗲𝘁 🔎", callback_data="full_report")]
    ])

    await message.answer(report, parse_mode="HTML", reply_markup=kb)


# --- ОБРАБОТЧИК КНОПКИ "ПОЛНЫЙ ОТЧЕТ" ---
@dp.callback_query(F.data == "full_report")
async def process_full_report(callback: types.CallbackQuery, state: FSMContext):
    data = await state.get_data()
    target = data.get("target", "@username") # Достаем юзернейм
    
    # Отвечаем на нажатие кнопки (убираем часики)
    await callback.answer()

    # Генерируем данные для твинков и слежки
    main_twin = random.choice(FAKE_NAMES)
    locations = random.sample(FAKE_LOCATIONS, 2)
    
    # Текст полного отчета
    full_report = (
        f"🕵️‍♂️ <b>ПОЛНЫЙ ОТЧЕТ ПО ЦЕЛИ {target}</b>\n"
        f"━━━━━━━━━━━━━━━━━━━━\n"
        f"🎭 <b>Скрытые связи (Твинки):</b>\n"
        f"Установлен основной аккаунт: <b>{main_twin}</b>\n"
        f"<i>Внимание! Цель сидит с фейка, но мы видим её реальный профиль.</i>\n\n"
        f"🎥 <b>Уличные камеры:</b>\n"
        f"Доступ к камерам города получен. Фото с последней фиксации:\n"
    )

    await callback.message.answer(full_report, parse_mode="HTML")
    
    # Отправляем "фото с камеры" (используем заглушку с интернета для имитации)
    # Мы используем ссылку на рандомную картинку с камеры видеонаблюдения
    camera_photo = "https://images.unsplash.com/photo-1517486808906-6ca8b3f04846?q=80&w=600&auto=format&fit=crop"
    
    await callback.message.answer_photo(
        photo=camera_photo,
        caption=f"📸 Фиксация цели {target}\nВремя: {random.randint(10,23)}:{random.randint(10,59)}\nМесто: {locations[0]}"
    )

    # Отправляем слежку
    track_report = (
        f"📡 <b>Включение режима слежки за {target}...</b>\n"
        f"Успешно. Последние перемещения за 24 часа:\n\n"
        f"1. {locations[0]} — {random.randint(10,14)}:{random.randint(10,59)}\n"
        f"2. {locations[1]} — {random.randint(15,20)}:{random.randint(10,59)}\n\n"
        f"<i>Данные обновляются в реальном времени.</i>"
    )
    
    await callback.message.answer(track_report, parse_mode="HTML")


# --- ЗАПУСК ---
async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
