from aiogram import types
from aiogram.dispatcher import FSMContext
from states.family_state import FamilyState
from keyboards.family_menu import family_menu
from utils.notifier import send_to_admin

def register_handlers(dp):
    @dp.message_handler(lambda m: m.text == "👨‍👩‍👧 Oilaviy tadbirlar")
    async def family(message: types.Message):
        await message.answer("Tadbir turini tanlang 👇", reply_markup=family_menu)
        await FamilyState.tadbir.set()

    @dp.message_handler(state=FamilyState.tadbir)
    async def tadbir_tanlash(message: types.Message, state: FSMContext):
        await state.update_data(tadbir=message.text)
        await message.answer("👤 Ismingizni yozing:")
        await FamilyState.next()

    @dp.message_handler(state=FamilyState.ism)
    async def ism_olish(message: types.Message, state: FSMContext):
        await state.update_data(ism=message.text)
        await message.answer("📞 Telefon raqamingizni yozing:")
        await FamilyState.next()

    @dp.message_handler(state=FamilyState.tel)
    async def tel_olish(message: types.Message, state: FSMContext):
        await state.update_data(tel=message.text)
        await message.answer("📅 Tadbir sanasi va joyini yozing:")
        await FamilyState.next()

    @dp.message_handler(state=FamilyState.sana)
    async def sana_olish(message: types.Message, state: FSMContext):
        data = await state.get_data()
        data["sana"] = message.text
        msg = (
            f"📩 <b>Yangi oilaviy tadbir buyurtmasi!</b>\n\n"
            f"📸 Tadbir: {data['tadbir']}\n"
            f"👤 Ism: {data['ism']}\n"
            f"📞 Tel: {data['tel']}\n"
            f"📅 Sana/Joy: {data['sana']}"
        )
        await send_to_admin(message.bot, msg)
        await message.answer("✅ Rahmat! Buyurtma yuborildi. Tez orada siz bilan bog‘lanamiz.")
        await state.finish()
