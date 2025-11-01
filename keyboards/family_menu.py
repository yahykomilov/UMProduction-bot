from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

family_menu = ReplyKeyboardMarkup(resize_keyboard=True)
buttons = [
    "To‘y marosimi", "Osh marosimi", "Bolajonlar tadbiri",
    "Tug‘ilgan kun", "Love Story", "Merry Me",
    "Fotiha to‘yi", "Kelin salom"
]
family_menu.add(*[KeyboardButton(b) for b in buttons])
