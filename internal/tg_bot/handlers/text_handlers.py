from aiogram import Router
from aiogram.types import Message

rt_text = Router()




@rt_text.message()
async def all_text(message: Message):
    await message.answer("Я такого не умею, напиши /help")