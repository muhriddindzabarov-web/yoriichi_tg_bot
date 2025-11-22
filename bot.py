import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart, Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
from aiogram import F 

# !!! ВАШ ТОКЕН !!!
BOT_TOKEN = "8337167898:AAHFfFtn8SJVPulTd02-JdvQwQNbIJi6848" 
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

# -------------------------------------------------------------
# 1. ID МЕНЕДЖЕРА (Ваш Chat ID для уведомлений)
# -------------------------------------------------------------
MANAGER_CHAT_ID = 1243561603 
# -------------------------------------------------------------

# --- I. ПОСТОЯННОЕ МЕНЮ (ReplyKeyboardMarkup) ---
catalog_btn = KeyboardButton(text="💰 КАТАЛОГ/ЦЕНЫ")
contact_btn = KeyboardButton(text="✍️ СВЯЗАТЬСЯ")
instructions_btn = KeyboardButton(text="❓ ИНСТРУКЦИЯ")

main_menu_keyboard = ReplyKeyboardMarkup(keyboard=[
    [catalog_btn],
    [instructions_btn],
    [contact_btn]
], resize_keyboard=True)

# --- II. ИНЛАЙН КНОПКИ (внутри сообщения) ---
inline_buy_button = InlineKeyboardButton(text="🛒 КУПИТЬ", callback_data="buy_cp") 
inline_contact_button = InlineKeyboardButton(text="✍️ СВЯЗАТЬСЯ", url="https://t.me/yoriichitj") 
# КНОПКА "НАЗАД"
inline_back_button = InlineKeyboardButton(text="🔙 НАЗАД", callback_data="back_to_menu") 

catalog_inline_keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [inline_buy_button, inline_contact_button],
    [inline_back_button]
])


# 2. ОБРАБОТЧИК КОМАНДЫ /start
@dp.message(CommandStart()) 
async def command_start_handler(message: types.Message) -> None:
    welcome_text = f"Привет, {message.from_user.full_name}! 👋\n\nЯ - магазин CP для Call of Duty Mobile. Выбери нужное действие в меню ниже."
    await message.answer(welcome_text, reply_markup=main_menu_keyboard)


# 3. ОБРАБОТЧИК КНОПКИ "КАТАЛОГ/ЦЕНЫ" (ТОЛЬКО ТЕКСТ)
@dp.message(Command("shop")) 
@dp.message(F.text == "💰 КАТАЛОГ/ЦЕНЫ")
async def command_shop_handler(message: types.Message) -> None:
    
    # --- Текст Каталога с Бриллиантами (💎) ---
    shop_caption = """✨ **КАТАЛОГ CP | CALL OF DUTY MOBILE** ✨

➡️ **Время залива:** от 5 до 10 минут

⬇️ **Цены:**
💎 **80 CP** - 150 ₽
💎 **420 CP** - 700 ₽
💎 **880 CP** - 1100 ₽
💎 **2400 CP** - 2400 ₽
💎 **5000 CP** - 4350 ₽
💎 **10800 CP** - 8400 ₽

🌐 **Вход через:** Activision, Google, Facebook""" 
    
    await message.answer(shop_caption, reply_markup=catalog_inline_keyboard, parse_mode="Markdown")


# 4. ОБРАБОТЧИК ДЛЯ КНОПКИ "ИНСТРУКЦИЯ"
@dp.message(F.text == "❓ ИНСТРУКЦИЯ")
async def command_instructions_handler(message: types.Message) -> None:
    instructions_text = """📖 **КАК ПОЛЬЗОВАТЬСЯ БОТОМ**

1. Нажмите **'💰 КАТАЛОГ/ЦЕНЫ'** чтобы увидеть актуальные цены на CP.
2. Выберите нужный пакет и нажмите **'🛒 КУПИТЬ'** под каталогом.
3. Вы получите наши реквизиты AliF для оплаты.
4. После оплаты ОБЯЗАТЕЛЬНО свяжитесь с менеджером (@yoriichitj), предоставив скриншот чека и данные для входа в игру."""
    
    await message.answer(instructions_text, parse_mode="Markdown")

# 5. ОБРАБОТЧИК ДЛЯ КНОПКИ "НАЗАД"
@dp.callback_query(F.data == "back_to_menu")
async def process_back_callback(callback: types.CallbackQuery):
    await callback.answer()
    
    welcome_text = f"Привет, {callback.from_user.full_name}! 👋\n\nЯ - магазин CP для Call of Duty Mobile. Выбери нужное действие в меню ниже."
    await callback.message.answer(welcome_text, reply_markup=main_menu_keyboard)
    
# 6. ОБРАБОТКА НАЖАТИЯ НА ИНЛАЙН КНОПКУ "КУПИТЬ"
@dp.callback_query(F.data == "buy_cp")
async def process_buy_callback(callback: types.CallbackQuery):
    
    # 1. ОТПРАВКА ИНСТРУКЦИЙ ПОЛЬЗОВАТЕЛЮ (Ваши реквизиты Алиф)
    await callback.answer(text="Переходим к оплате...")
    
    payment_instructions = """💰 **ИНСТРУКЦИИ ПО ОПЛАТЕ** 💰

Для оплаты переведите нужную сумму на:

💳 **Карта Visa (Алиф):** 4444 8888 1036 7544
📲 **Кошелек Алиф Мобили:** +992 00 9666 339

После оплаты, пожалуйста, **ОБЯЗАТЕЛЬНО** свяжитесь с менеджером (@yoriichitj) и предоставьте:
1. Скриншот чека об оплате.
2. Логин и пароль от вашего аккаунта CoD Mobile."""
    
    await callback.message.answer(payment_instructions, parse_mode="Markdown")
    
    # 2. ОТПРАВКА УВЕДОМЛЕНИЯ МЕНЕДЖЕРУ (ВАЖНО! ИСПРАВЛЕНО НА HTML)
    user_name = callback.from_user.full_name
    user_id = callback.from_user.id
    user_mention = f"@{callback.from_user.username}" if callback.from_user.username else f"Пользователь с ID {user_id}"
    
    manager_alert = f"🔔 **НОВЫЙ ПОТЕНЦИАЛЬНЫЙ ЗАКАЗ!**\n\n"\
                    f"Пользователь {user_name} ({user_mention}) нажал кнопку 'КУПИТЬ'.\n"\
                    f"Он получил инструкции по оплате. СВЯЖИТЕСЬ С НИМ!\n"\
                    f"ID пользователя: <code>{user_id}</code>" # Используем <code> для избежания ошибок парсинга
    
    try:
        await bot.send_message(MANAGER_CHAT_ID, manager_alert, parse_mode="HTML") # <-- ИСПОЛЬЗУЕМ HTML
    except Exception as e:
        print(f"Ошибка отправки уведомления менеджеру: {e}")


# --- ОСНОВНОЙ ЗАПУСК ---
async def main() -> None:
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())