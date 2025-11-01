from aiogram import types
from keyboards.main_menu import main_menu

def register_handlers(dp):
    @dp.message_handler(commands=['start'])
    async def start(message: types.Message):
        await message.answer(
            "🎥 <b>Usmanov Production</b> botiga xush kelibsiz!\n\n"
            "Quyidagi menyudan tanlang 👇",
            parse_mode="HTML",
            reply_markup=main_menu
        )
