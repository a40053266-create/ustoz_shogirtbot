from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message
from buttons import start_button

s_router = Router()

@s_router.message(Command('start'))
async def start_handler(message: Message):
    await message.answer(
        "Assalom alekum botga xush kelibsiz😁", reply_markup=start_button
    )