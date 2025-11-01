from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

main_menu = ReplyKeyboardMarkup(resize_keyboard=True)
main_menu.add(
    KeyboardButton("👨‍👩‍👧 Oilaviy tadbirlar"),
    KeyboardButton("💡 Pullik maslahat"),
    KeyboardButton("📸 Portfolio"),
    KeyboardButton("📞 Aloqa")
)
