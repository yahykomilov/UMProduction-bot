from aiogram import types
from aiogram.dispatcher import FSMContext
from states.consult_state import ConsultState
from utils.notifier import send_to_admin

def register_handlers(dp):
    @dp.message_handler(lambda m: m.text == "💡 Pullik maslahat")
    async def consult(message: types.Message):
        await message.answer("Ismingizni yozing:")
        await ConsultState.ism.set()

    @dp.message_handler(state=ConsultState.ism)
    async def ism_olish(message: types.Message, state: FSMContext):
        await state.update_data(ism=message.text)
        await message.answer("📞 Telefon raqamingizni yozing:")
        await ConsultState.next()

    @dp.message_handler(state=ConsultState.tel)
    async def tel_olish(message: types.Message, state: FSMContext):
        await state.update_data(tel=message.text)
        await message.answer("🧠 Qaysi mavzu bo‘yicha maslahat kerak?")
        await ConsultState.next()

    @dp.message_handler(state=ConsultState.mavzu)
    async def mavzu_olish(message: types.Message, state: FSMContext):
        data = await state.get_data()
        data["mavzu"] = message.text
        msg = (
            f"💬 <b>Yangi konsultatsiya so‘rovi!</b>\n\n"
            f"👤 Ism: {data['ism']}\n"
            f"📞 Tel: {data['tel']}\n"
            f"🧠 Mavzu: {data['mavzu']}"
        )
        await send_to_admin(message.bot, msg)
        await message.answer("✅ Rahmat! Tez orada siz bilan bog‘lanamiz.")
        await state.finish()
