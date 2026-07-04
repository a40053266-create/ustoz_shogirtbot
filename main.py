import asyncio
from config import bot, dp

from handlers.ish import i_router
from handlers.start import s_router

dp.include_router(s_router)
dp.include_router(i_router)

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    print('Bot is running...')
    asyncio.run(main())
