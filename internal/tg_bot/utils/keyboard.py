from aiogram.utils.keyboard import ReplyKeyboardBuilder

def get_menu():
    rkb = ReplyKeyboardBuilder()
    rkb.button(text="Заказать пиццу")
    rkb.button(text="История заказов")

    rkb.adjust(2)
    return rkb.as_markup(resize_keyboard=True, one_time_keyboard=True)