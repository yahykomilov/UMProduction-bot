from aiogram import types

def register_handlers(dp):
    @dp.message_handler(lambda m: m.text == "📞 Aloqa")
    async def contact(message: types.Message):
        await message.answer(
            "📞 <b>Usmanov Production</b>\n\n"
            "📲 Telegram: @Smart_media_uz\n"
            "📱 Telefon: +998 98 311 20 28\n"
            "📸 Instagram: @smart_media.uz",
            parse_mode="HTML"
        )
