from aiogram.dispatcher.filters.state import State, StatesGroup

class ConsultState(StatesGroup):
    ism = State()
    tel = State()
    mavzu = State()
