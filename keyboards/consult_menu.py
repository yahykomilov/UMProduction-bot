# keyboards/consult_menu.py
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

consult_menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="🎬 Video bo‘yicha maslahat")],
        [KeyboardButton(text="📸 Foto bo‘yicha maslahat")],
        [KeyboardButton(text="📢 Marketing bo‘yicha maslahat")],
        [KeyboardButton(text="💰 Narx va to‘lov haqida")],
        [KeyboardButton(text="⬅️ Orqaga")]
    ],
    resize_keyboard=True
)
