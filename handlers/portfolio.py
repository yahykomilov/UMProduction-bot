from aiogram import types

def register_handlers(dp):
    @dp.message_handler(lambda m: m.text == "📸 Portfolio")
    async def portfolio(message: types.Message):
        await message.answer(
            "🎞 Bizning Instagram sahifamiz:\n👉 https://instagram.com/smart_media.uz"
        )
