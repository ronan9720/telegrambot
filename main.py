import asyncio
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.utils.keyboard import InlineKeyboardBuilder

# Токен от @BotFather
TOKEN = "ВАШ_ТОКЕН"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Главное меню
def main_menu():
    builder = InlineKeyboardBuilder()
    builder.row(types.InlineKeyboardButton(text="💎 Mobile Legends", callback_data="game_mlbb"))
    builder.row(types.InlineKeyboardButton(text="🔫 PUBG Mobile", callback_data="game_pubg"))
    builder.row(types.InlineKeyboardButton(text="🎮 Steam Wallet", callback_data="game_steam"))
    builder.row(types.InlineKeyboardButton(text="👤 Мой профиль", callback_data="profile"))
    return builder.as_markup()

@dp.message(CommandStart())
async def start_cmd(message: types.Message):
    await message.answer(
        "Добро пожаловать в магазин игровых валют! 🎮\nВыберите нужную категорию:",
        reply_markup=main_menu()
    )

@dp.callback_query(F.data == "game_mlbb")
async def mlbb_menu(callback: types.Callback_query):
    builder = InlineKeyboardBuilder()
    # Пример списка товаров
    builder.row(types.InlineKeyboardButton(text="86 Diamonds — 150 руб.", callback_data="buy_ml_86"))
    builder.row(types.InlineKeyboardButton(text="172 Diamonds — 300 руб.", callback_data="buy_ml_172"))
    builder.row(types.InlineKeyboardButton(text="⬅️ Назад", callback_data="back_to_main"))
    
    await callback.message.edit_text("Выберите количество алмазов MLBB:", reply_markup=builder.as_markup())

@dp.callback_query(F.data == "back_to_main")
async def back_to_main(callback: types.Callback_query):
    await callback.message.edit_text("Выберите нужную категорию:", reply_markup=main_menu())

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())