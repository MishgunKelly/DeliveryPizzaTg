import os

from aiogram import Bot, Dispatcher
from aiogram.types import BotCommand
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
if BOT_TOKEN is None:
    raise OSError("bot token not found")


def get_cmds():
    cmds = [
        BotCommand(command="help", description="Помощь"),
        BotCommand(command="menu", description="Вывести меню"),
    ]
    return cmds

bot = Bot(BOT_TOKEN)
dp = Dispatcher()
