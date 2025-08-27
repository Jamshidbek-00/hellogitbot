import asyncio

from aiogram import Bot, Dispatcher

bot = Bot("7633355272:AAE5EPOEpydKKIZMMCVE5FHTu59wWDHBwE8")
dp = Dispatcher()

async def main():
    print("bot ishga tushdi")
    await dp.start_polling(bot)

if __name__ == '__name__':
    asyncio.run(main())