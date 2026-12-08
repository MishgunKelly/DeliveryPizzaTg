from aiogram import Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message

from internal.tg_bot.utils.keyboard import get_menu

rt_command = Router()


@rt_command.message(CommandStart())
async def all_text(message: Message):
    await message.answer("Приветствую в моем боте")


@rt_command.message(Command("help"))
async def all_text(message: Message):
    await message.answer("Сам себе помоги")


@rt_command.message(Command("menu"))
async def all_text(message: Message):
    await message.answer("Вот меню:", reply_markup=get_menu())