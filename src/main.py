import asyncio
from internal.tg_bot.bot import bot, dp, get_cmds
from internal.tg_bot.handlers.commands_handlers import rt_command
from internal.tg_bot.handlers.text_handlers import rt_text


async def main():
    dp.include_routers(rt_command, rt_text)
    await bot.set_my_commands(get_cmds())
    await dp.start_polling(bot)


if __name__ == '__main__':
    asyncio.run(main())